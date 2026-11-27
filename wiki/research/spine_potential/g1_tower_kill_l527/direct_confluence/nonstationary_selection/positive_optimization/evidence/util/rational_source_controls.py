"""Finite rational-source controls, exact full images, and primitive odd parts.

These are finite controls, not evidence of an H1 realization or a cofinal
height theorem. All predicates use integers and fail under Python -O too.
"""
from fractions import Fraction
from math import gcd

import evaluated_image_residual as R
import positive_minimum as X
import tail_image as P


def require(condition, label):
    if not condition:
        raise ArithmeticError(label)


def v2(x):
    require(x != 0, 'finite valuation requires nonzero input')
    return (x & -x).bit_length() - 1


def source(q, x0, length=512):
    cs = [0] * (length + 1)
    x, odd, even, steps = x0, 0, 0, 0
    while odd <= length:
        if x % 2:
            odd += 1
            x = (3 * x + q) // 2
        else:
            cs[odd] += 1 << even
            even += 1
            x //= 2
        steps += 1
        require(steps < 100000, 'bounded literal-source generation')
    bits = 256
    modulus = 1 << bits
    w = 2 * pow(3, -1, modulus) % modulus
    c = -sum(cs[k] * pow(w, k, modulus) for k in range(bits)) % modulus
    require(c == (x0 + q) * pow(q, -1, modulus) % modulus,
            'literal word source equals its rational normalized seed')
    return cs


def test_images(q, x0):
    cs = source(q, x0)
    C = Fraction(x0 + q, q)
    p, den = C.numerator, C.denominator
    cap = max(abs(p), den)
    out = []
    for n, N in ((8, 12), (16, 24), (25, 40)):
        B, E, alpha = P.prepare(cs, n, N)
        require(X.odd_image(E) is not None, 'fixed original image has full rank')
        active = [alpha[j] for j in range(n + 1)
                  if any(B[i, j] for i in range(B.nrows()))]
        best = None
        for t in range(min(active), max(active) + 1):
            eye = R.eye(B.nrows())
            Z = P.impose(eye, B, alpha, t, n)
            ans = X.minimum_at(B, E, Z, n, N, t, cs)
            require(ans is not None, 'positive raw image throughout the declared domain')
            check_image(ans, B, E, cs, n, N, p, den, t)
            co = P.rows(ans['lift'] * B)[0]
            require(min(alpha[j]+v2(co[j]) for j in range(n+1) if co[j]) >= t,
                    'every original raw-tail coordinate paid')
            require((1 << t) <= cap * ans['height'], 'raw all-image rational height cap')
            if best is None or (best['height'] << t) > (ans['height'] << best['t']):
                best = dict(t=t, height=ans['height'], guaranteed=ans['guaranteed'])
        out.append(dict(kind='raw', n=n, N=N, levels=max(active)-min(active)+1, best=best))
        for t in (40, 64, 96, 128):
            L = max(N, t)
            Z, tail_alpha, head = R.constrain(B, E, cs, n, N, L, t)
            ans = X.minimum_at(B, E, Z, n, N, t, cs)
            require(ans is not None, 'positive residual image throughout the declared domain')
            check_image(ans, B, E, cs, n, N, p, den, t)
            co = P.rows(ans['lift'] * B)[0]
            require(min(tail_alpha[j]+v2(co[j]) for j in range(n+1) if co[j]) >= t,
                    'every original evaluated-tail coordinate paid')
            require(int((ans['lift'] * head)[0, 0]) % (1 << t) == 0,
                    'complete evaluated residual congruence')
            require((1 << t) <= cap * ans['height'], 'full-residual rational height cap')
            out.append(dict(kind='residual', n=n, N=N, L=L, t=t,
                            height=ans['height'], guaranteed=ans['guaranteed']))
    return dict(q=q, x0=x0, C=[p, den], cap=cap, cases=out)


def check_image(ans, B, E, cs, n, N, p, den, t):
    co = P.rows(ans['lift'] * B)[0]
    U = P.H.pair(co, n)
    P.H.contact(U, P.fmpq_poly(cs), n, N)
    require(P.original_image(U, n, 3) == tuple(ans['original']), 'original contact lift')
    av, bv = ans['original']
    require(av >= 0 and bv >= 0 and av + bv > 0, 'positive nonroot image')
    g = gcd(av, bv)
    a, b = av // g, bv // g
    value = p * a + den * b
    require(value > 0 and v2(value) >= t - v2(g), 'rational source checks full content')


def test_primitive_oddparts():
    checks = 0
    for C in range(2, 102):
        y, a, sigma = C, 1, 0
        for n in range(120):
            d = v2(y)
            m = y >> d
            g = gcd(a, sigma)
            require(g % 2 == 1 and m % g == 0, 'full content divides endpoint odd part')
            require(a*C+sigma == (1 << n)*y, 'whole-prefix affine identity')
            height = (a+sigma)//g
            middle = (1 << (n+d))*(m//g)
            require(height <= middle <= C*height, 'primitive odd-part two-sided bound')
            if y % 2 == 0:
                y = 3*y//2
                a *= 3
                sigma *= 3
            else:
                y = (y+1)//2
                sigma += 1 << n
            checks += 1
    return checks


def test_denominators():
    data = []
    for q, x0 in ((1, 27), (3, 1), (5, 1), (7, 27)):
        cs = source(q, x0)
        C = Fraction(x0+q, q)
        prev = 0
        ds = []
        for k, c in enumerate(cs[:32]):
            g = ((C if k == 0 else 3*prev)+c)/2
            require((C.denominator*g).denominator == 1, 'qG integral')
            expected = C.denominator//gcd(C.denominator, 3**k)
            require(g.denominator == expected, 'exact quotient denominator')
            ds.append(g.denominator)
            prev = g
        data.append(dict(q=q, x0=x0, C=str(C), quotient_denominators=ds[:8]))
    return data


def test_quotient_states():
    checks = 0
    for C in range(2, 102):
        x, E, previous = C-1, 0, 0
        for k in range(64):
            E_before = E
            while x % 2 == 0:
                x //= 2
                E += 1
            coefficient = (1 << E) - (1 << E_before)
            numerator = (C if k == 0 else 3*previous) + coefficient
            if numerator % 2:
                raise ArithmeticError('nonintegral original quotient')
            g = numerator//2
            if 2*g != (1 << E)*(x+1):
                raise ArithmeticError('literal quotient/state identity')
            previous = g
            x = (3*x+1)//2
            checks += 1
    return checks
