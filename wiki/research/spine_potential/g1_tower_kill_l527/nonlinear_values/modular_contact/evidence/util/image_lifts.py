"""Exact constructive lifts of retained correction-image witnesses.

Only standard-library arithmetic is used. No shortest-vector or closest-vector
claim is checked: the supplied image coefficients are finite witnesses.
"""

from __future__ import annotations

from fractions import Fraction as F
from math import gcd

from .witness_checks import coefficients, product as conv, value


def ev(a, x, modulus=None):
    out = 0
    for c in reversed(a):
        out = out * x + c
        if modulus is not None:
            out %= modulus
    return out


def val(n):
    if not n:
        raise ArithmeticError('valuation of zero')
    return (abs(n) & -abs(n)).bit_length() - 1


def floorlog(q):
    h = q.numerator.bit_length() - q.denominator.bit_length()
    if (
        (q.numerator < (q.denominator << h))
        if h >= 0
        else ((q.numerator << -h) < q.denominator)
    ):
        h -= 1
    return h


def ck(ok, reason):
    if not ok:
        raise ArithmeticError(reason)


def xgcd(a, b):
    g, s, t = abs(a), 1 if a >= 0 else -1, 0
    h, u, v = abs(b), 0, 1 if b >= 0 else -1
    while h:
        quotient = g // h
        g, h, s, u, t, v = h, g - quotient * h, u, s - quotient * u, v, t - quotient * v
    return g, s, t


def bezout(values):
    g, coeff = 0, []
    for value in values:
        new_g, s, t = xgcd(g, value)
        coeff = [s * c for c in coeff] + [t]
        g = new_g
        if g == 1:
            coeff += [0] * (len(values) - len(coeff))
            break
    ck(sum(a * b for a, b in zip(values, coeff)) == g, 'Bezout')
    return g, coeff


def digit_lift(a, p, n):
    """Return A with p^n A(2/p)=a, using bounded rational-base digits."""
    residue = a
    digits = []
    for j in range(n):
        scale = p ** (n - j)
        parity = residue % 2
        digit = parity + 2 * round((F(residue, scale) - parity) / 2)
        ck((residue - digit * scale) % 2 == 0, 'digit parity')
        digits.append(digit)
        residue = (residue - digit * scale) // 2
        ck(abs(residue) <= F(p, 2) * p ** (n - j - 1), 'digit remainder bound')
    digits.append(residue)
    ck(
        sum(d * 2**j * p ** (n - j) for j, d in enumerate(digits)) == a,
        'digit lift value',
    )
    ck(max(map(abs, digits)) <= F(abs(a), p**n) + F(p + 3, 2), 'digit height bound')
    return digits


def source_from_image(f, p, L, D, J, image):
    """Lift a correction image, with no prescribed base included."""
    q = F(2, p)
    n = L - J
    h, beta = bezout(f[1 : n + 1])
    ck(h > 0 and h % 2 == 1, 'odd coefficient gcd')
    ck(all(w % 2**J == 0 for w in image), 'correction image divisibility')
    rr = ev(f[: L + 1], 2 * pow(p, -1, 1 << (L + 1)), 1 << (L + 1))
    ck(ev(image, rr, 1 << (L + 1)) == 0, 'old contact')
    ck(sum(image) % h == 0, 'odd image congruence')
    powers = [[1] + [0] * L]
    for k in range(D):
        powers.append(conv(powers[-1], f[: L + 1], L))
    A = [[0] * (L + 1) for k in range(D + 1)]
    for k in range(1, D + 1):
        A[k][J:] = digit_lift(image[k] // 2**J, p, n)

    def numerator():
        return [
            -sum(
                A[k][j] * powers[k][i - j]
                for k in range(1, D + 1)
                for j in range(i + 1)
            )
            for i in range(L + 1)
        ]

    A[0] = numerator()
    current = [sum(a * 2**j * p ** (L - j) for j, a in enumerate(row)) for row in A]
    ck(current[1:] == image[1:], 'nonconstant image lift')
    delta = image[0] - current[0]
    ck(delta % (2 ** (L + 1) * h) == 0, 'constant correction divisor')
    multiplier = delta // (2 ** (L + 1) * h)
    for d, coeff in enumerate(beta, 1):
        A[1][L - d] -= 2 * multiplier * coeff
        A[1][L - d + 1] += p * multiplier * coeff
    A[0] = numerator()
    actual = [sum(a * 2**j * p ** (L - j) for j, a in enumerate(row)) for row in A]
    ck(actual == image, 'complete image lift')
    ck(
        all(A[k][j] == 0 for k in range(1, D + 1) for j in range(J)),
        'high source support',
    )
    return A, h, beta, powers


def verify(w):
    p, L, D, nu, J, b = (w[k] for k in ('p', 'L', 'D', 'T', 'J', 'b'))
    q = F(2, p)
    f = coefficients(w['label'], nu)
    correction = [2**J * a for a in w['E']]
    source, h, beta, powers = source_from_image(f, p, L, D, J, correction)
    ck(h == w['h'], 'retained odd image modulus')
    source[1][0] += 1
    for i in range(L + 1):
        source[0][i] -= f[i]
    B = sum(f[i] * 2**i * p ** (L - i) for i in range(L + 1))
    base = [-B, p**L] + [0] * (D - 1)
    image = [a + c for a, c in zip(base, correction)]
    ck(
        [sum(a * 2**i * p ** (L - i) for i, a in enumerate(row)) for row in source]
        == image,
        'entire literal image',
    )
    ck(
        all(
            source[0][i]
            + sum(
                source[k][j] * powers[k][i - j]
                for k in range(1, D + 1)
                for j in range(i + 1)
            )
            == 0
            for i in range(L + 1)
        ),
        'literal numerator identity',
    )
    # Check with the finite rational prefix, independently of the modular
    # arithmetic used to propose the image. Omitted terms have order >=nu.
    residual = value(image, value(f[:nu], q))
    ck(
        not residual or val(residual.numerator) - val(residual.denominator) >= nu,
        'finite rational prefix order',
    )
    content = gcd(*image)
    ck(content > 0, 'nonzero image')
    cost = sum(
        abs(a) * 2**i * p ** (L - i) * b**k
        for k, row in enumerate(source)
        for i, a in enumerate(row)
    )
    gain = F(2**nu * (content >> val(content)), cost)
    ck(
        floorlog(gain) == w['gain_floor'] and (gain > 1) == w['good'],
        'complete primitive gain',
    )
    total = value(f[: L + 1], q)
    E = sum(
        abs(source[k][j]) * q**j * (b**k + value(powers[k][: L - j + 1], q))
        for k in range(1, D + 1)
        for j in range(J, L + 1)
    )
    C = (
        2
        * sum(
            abs(v) * q ** (-d) * (b + value(f[: d + 1], q))
            for d, v in enumerate(beta, 1)
        )
        / h
    )
    bound_B = sum(
        (F(abs(correction[k]), p**L) + F(p + 3, 2) * q**J)
        * (b**k + value(powers[k], q))
        for k in range(1, D + 1)
    ) / (1 - q)
    bound = (1 + C) * bound_B + C * F(abs(correction[0]), p**L)
    ck(E <= bound and cost <= p**L * (b + total + E), 'constructive full cost bounds')
    ck(
        [F(E / (1 + total)).numerator, F(E / (1 + total)).denominator]
        == w['correction_ratio'],
        'retained exact correction ratio',
    )
    ck(
        [F(bound / (1 + total)).numerator, F(bound / (1 + total)).denominator]
        == w['proven_bound_ratio'],
        'retained exact theorem bound',
    )
    guard = w['sign'] == -1 and E < 1 + total
    signed = [a * w['sign'] ** k for k, a in enumerate(image)]
    roots = [z for z in range(1, b + 1) if value(signed, z) == 0]
    ck(
        guard == w['guard'] and roots == w['roots'] and (not guard or not roots),
        'sign guard and bank roots',
    )
    control = {
        'digit_bank_7': 7,
        'plus_cycle': 1,
        'minus_cycle': 5,
        'five_cycle': 3,
    }.get(w['label'])
    if control is not None:
        ck(gain <= 1 or value(signed, control) == 0, 'control retains original root')
    if w['label'] == 'digit_bank_7':
        # A genuinely inhomogeneous obstruction: a small box is not forced
        # to meet this coset even though it has many homogeneous short rows.
        target = p**L * (7 + total)
        ck(target.denominator == 1 and target < 2 ** (nu - 1), 'nearest residue regime')
        ck(
            sum(abs(a) * 7**k for k, a in enumerate(w['E'])) >= target / 2**J,
            'digit image-coset lower bound',
        )
    return dict(
        gain_floor=floorlog(gain),
        guard=guard,
        roots=roots,
        theorem_guard=bound < 1 + total,
    )


def algebra_checks():
    for p in (3, 5):
        for n in range(9):
            for a in (-11 * p**n, -(p**n), -17, -1, 0, 1, 17, p**n, 11 * p**n):
                digit_lift(a, p, n)
    f = [1] + [3 * 4**j for j in range(8)]
    r = ev(f[:7], 2 * pow(3, -1, 128), 128)
    ck(r == 51, 'odd-gcd counterexample prefix')
    bad = [-204, 4, 0]
    ck(
        ev(bad, r, 128) == 0 and sum(bad) % 3 != 0,
        'missing odd congruence counterexample',
    )
    source_from_image(f, 3, 6, 2, 2, [-76, 4, 0])
    # Arbitrary nonconstant image coefficients, for h divisible by p and
    # for h coprime to p; CRT supplies exactly the two constant conditions.
    for p, h in ((3, 3), (5, 7), (3, 1)):
        f = [1] + [h * 2**j for j in range(8)]
        L, J, D = 6, 2, 3
        r = ev(f[: L + 1], 2 * pow(p, -1, 128), 128)
        for top in ((0, 0, 0), (4, -12, 20), (-20, 8, -4)):
            w0 = -sum(c * r**k for k, c in enumerate(top, 1)) % 128
            if h > 1:
                w0 += 128 * ((-sum(top) - w0) * pow(128, -1, h) % h)
            source_from_image(f, p, L, D, J, [w0] + list(top))
    return True


def raw_block_checks():
    # A single exact specified H1 word instantiates the uniform algebraic
    # deficit proof. This does not enumerate a class or certify H1 by sampling.
    results = []
    for s in (9, 10):
        shallow = [2 * r + (r.bit_count() ** 2) % (r // 2 + 1) for r in range(1, s)]
        L = sum(4 * r + h for r, h in enumerate(shallow, 1))
        G = sum(1 + h for h in shallow)
        T = L + 4 * s + G
        f = coefficients('rough_filler', T)
        B = sum(f[i] * 2**i * 3 ** (L - i) for i in range(L + 1))
        ck(gcd(3**L, B) == 1, 'raw source primitive content')
        cost = 3**L + B
        ck(2**T < cost, 'raw deep-block deficit')
        residual = 3**L * value(f[: T + 2], F(2, 3)) - B
        ck(val(residual.numerator) - val(residual.denominator) == T, 'raw exact order')
        results.append((T, cost))
    ck(
        2 ** sum(t for t, w in results) < results[0][1] * results[1][1],
        'raw product remains deficient with full content',
    )
    return True
