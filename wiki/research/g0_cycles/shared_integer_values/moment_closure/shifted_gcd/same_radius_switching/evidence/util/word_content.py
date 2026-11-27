"""Polynomial versus numerical cancellation in the full path sum.

The compressed numerical witness is checked without expanding its word."""
from util.checks import require
from collections import defaultdict
from functools import reduce
from itertools import product
from math import gcd, lcm
from sympy import Poly, Symbol, cyclotomic_poly, divisors
X = Symbol('X')

def word_data(w, r, s):
    p = q = 1
    u = 0
    for x in w:
        a, b = (3 ** (r + x), 2 ** (s + x))
        p, q, u = (a * p, b * q, a * u + b * q)
    return (p, q, u)

def period(w):
    return next((t for t in divisors(len(w)) if all((w[j] == w[j % t] for j in range(len(w))))))

def structure(w):
    m, k = (len(w), sum(w))
    g = gcd(m, k)
    n = m // g
    groups = defaultdict(list)
    bj = 0
    for j, x in enumerate(w, 1):
        bj += x
        groups[k * j - m * bj].append(j // n % g)
    polys = [Poly(sum((X ** t for t in positions)), X) for positions in groups.values()]
    W = reduce(lambda a, b: a.gcd(b), polys, Poly(X ** g - 1, X))
    R = Poly(X ** g - 1, X).exquo(W)
    require(W.eval(1) != 0 and R.eval(1) == 0, 'exact obligation: W.eval(1) != 0 and R.eval(1) == 0')
    orders = [int(e) for e in divisors(g) if R.rem(Poly(cyclotomic_poly(e, X), X)).is_zero]
    t = lcm(*orders)
    require(period(w) == n * t, 'exact obligation: period(w) == n * t')
    if period(w) == m and g > 1:
        require(R.degree() >= 2, 'exact obligation: R.degree() >= 2')
    return (g, n, W, R, orders)

def hom(poly, a, b):
    d = poly.degree()
    return sum((int(c) * a ** i * b ** (d - i) for (i,), c in poly.terms()))

def check_all():
    checked = 0
    for m in range(1, 10):
        for w in product((0, 1), repeat=m):
            g, n, W, R, orders = structure(w)
            for r, s in ((3, 5), (8, 13), (266, 422)):
                p, q, u = word_data(w, r, s)
                aa, bb = (2 ** ((s * m + sum(w)) // g), 3 ** ((r * m + sum(w)) // g))
                GG = hom(W, aa, bb)
                DD = hom(R, aa, bb)
                require(GG * DD == q - p and u % GG == 0, 'exact obligation: GG * DD == q - p and u % GG == 0')
                require(gcd(abs(q - p), u) == abs(GG) * gcd(abs(DD), u // GG), 'exact obligation: gcd(abs(q - p), u) == abs(GG) * gcd(abs(DD), u // GG)')
            checked += 1
    print('Exact structural/numerical factorization:', checked, 'words at 3 slope pairs', flush=True)
    w = tuple((int(x) for i in range(6) for x in ('01', '01', '10')[i % 3] + ('001', '010')[i % 2]))
    g, n, W, R, orders = structure(w)
    require((len(w), sum(w), g, n, period(w)) == (30, 12, 6, 5, 30), 'exact obligation: (len(w), sum(w), g, n, period(w)) == (30, 12, 6, 5, 30)')
    require(W == Poly(X ** 2 - X + 1, X), 'exact obligation: W == Poly(X ** 2 - X + 1, X)')
    print('Primitive top-factor counterexample:', ''.join(map(str, w)), 'W=', W.as_expr(), 'R=', R.as_expr(), flush=True)
    for r, s in ((3, 5), (5, 8), (8, 13), (13, 21), (266, 422)):
        p, q, u = word_data(w, r, s)
        if q <= p:
            print('slope pair', r, s, 'not positive-closing')
            continue
        U, V = ((s * len(w) + sum(w)) // g, (r * len(w) + sum(w)) // g)
        G = hom(W, 2 ** U, 3 ** V)
        Dr = (q - p) // G
        Sr = u // G
        ga = gcd(Dr, Sr)
        require(gcd(q - p, u) == G * ga, 'exact obligation: gcd(q - p, u) == G * ga')
        print('pair', r, s, 'D bits', (q - p).bit_length(), 'structural bits', G.bit_length(), 'residual bits', Dr.bit_length(), 'accidental gcd', ga, 'primitive offset bits', (Dr // ga).bit_length(), flush=True)
    base = (0, 1)
    alt = (1, 0)
    p, q, su = word_data(base, 1, 2)
    D = q - p
    _, _, sv = word_data(alt, 1, 2)
    require(D > 0, 'exact obligation: D > 0')
    w = base + alt * 2
    require(period(w) == len(w), 'exact obligation: period(w) == len(w)')
    p, q, sw = word_data(w, 1, 2)
    require(structure(w)[2] == Poly(1, X), 'exact obligation: structure(w)[2] == Poly(1, X)')
    require(sw % D == 0, 'exact obligation: sw % D == 0')
    print('Residual base factor can cancel numerically: base D=', D, 'primitive length', len(w), 'S divisible by base D', sw % D == 0, flush=True)
    p, q, su = word_data(base, 266, 422)
    _, _, sv = word_data(alt, 266, 422)
    D = q - p
    require(gcd(su - sv, D) == 1 and gcd(sv, D) == 1, 'exact obligation: gcd(su - sv, D) == 1 and gcd(sv, D) == 1')
    ell = -sv * pow(su - sv, -1, D) % D
    require(0 < ell < D, 'exact obligation: 0 < ell < D')
    g = D * ell + 1
    require(0 < ell < g and gcd(g, ell) == 1, 'exact obligation: 0 < ell < g and gcd(g, ell) == 1')
    require((ell * su + (g - ell) * sv) % D == 0, 'exact obligation: (ell * su + (g - ell) * sv) % D == 0')
    print('ACTUAL compressed primitive U^ell V^(g-ell):', 'base D bits', D.bit_length(), 'ell bits', ell.bit_length(), 'g bits', g.bit_length(), 'W=1 via gcd(g,ell)=1; full base D divides S numerically', flush=True)
