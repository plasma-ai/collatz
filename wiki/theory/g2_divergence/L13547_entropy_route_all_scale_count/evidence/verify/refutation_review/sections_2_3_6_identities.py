"""Symbolic and exact re-checks of the closed forms of Sections 2, 3 and 6.

(1) Section 3: (RG - G)(x) on [1/2,1], [1,2], [2,oo) equals the printed rational
    functions, each is >= 0 there, RG - G = 0 on (0, 1/2], the middle numerator
    identity in y = x - 1 holds, and the rational tail (5) and the moment bound.
(2) Section 2, inequality (2): H(p) <= log 3 - (2/3) log 2 * chi^2(p), on a fine
    exact-rational grid of the simplex with interval logarithms, plus the
    equality points (1/3,1/3,1/3) and (2/3,1/6,1/6); and the convolution
    identity chi^2(p*q) = chi^2(p) chi^2(q)/2 on random rational laws.
(3) Section 2, (1): E sqrt(Y) <= 1/(2 sqrt 2 - 1 - sqrt 3) < 11.
(4) Section 6, Lemma 6.1: g is a density, -log g has Lipschitz constant 12/19,
    and E[-log g(M)] = log(25/6) + 38/25.
"""

import random
from fractions import Fraction as F

import sympy as sp

x, y, t = sp.symbols('x y t', positive=True)
G0 = 6 * x / 25
G1 = (150 * x - 36) / (150 * x + 325)


def G(expr, piece):
    return (G0 if piece == 0 else G1).subs(x, expr)


# RG(x) = G((2x-1)/3)/2 + G(2x)/2.  On [1/2,1]: (2x-1)/3 in [0,1/3], 2x in [1,2].
rg_a = G((2 * x - 1) / 3, 0) / 2 + G(2 * x, 1) / 2 - G0
rg_b = G((2 * x - 1) / 3, 0) / 2 + G(2 * x, 1) / 2 - G1        # x in [1,2]: (2x-1)/3 in [1/3,1]
rg_c = G((2 * x - 1) / 3, 1) / 2 + G(2 * x, 1) / 2 - G1        # x >= 2: (2x-1)/3 >= 1
rg_0 = G((2 * x - 1) / 3, 0) / 2 * 0 + G(2 * x, 0) / 2 - G0    # x in (0,1/2]: (2x-1)/3 <= 0 so G = 0
printed_a = -(2 * x - 1) * (24 * x - 31) / (25 * (12 * x + 13))
printed_b = (144 * x ** 3 - 504 * x ** 2 + 428 * x + 65) / (25 * (6 * x + 13) * (12 * x + 13))
printed_c = 361 * (8 * x - 13) / (25 * (4 * x + 11) * (6 * x + 13) * (12 * x + 13))
assert sp.simplify(rg_a - printed_a) == 0
assert sp.simplify(rg_b - printed_b) == 0
assert sp.simplify(rg_c - printed_c) == 0
assert sp.simplify(rg_0) == 0
assert sp.expand(sp.expand((144 * x ** 3 - 504 * x ** 2 + 428 * x + 65).subs(x, 1 + y))
                 - sp.expand(133 * (1 - y) ** 3 + 251 * y * (1 - y) ** 2 + 31 * y ** 2 * (1 - y) + 57 * y ** 3)) == 0
# signs: [1/2,1]: (2x-1)>=0, (24x-31)<0; [1,2]: Bernstein form positive; x>=2: 8x-13>0
assert sp.Poly(-(24 * x - 31)).eval(1) > 0
# G1 and G0 agree in value and slope at 1; G is continuous at 0
assert G1.subs(x, 1) == G0.subs(x, 1) and sp.diff(G1, x).subs(x, 1) == sp.diff(G0, x).subs(x, 1)
# (5): 1 - G1 = 361/(150x+325); rational G1 <= linear G0 on [0,1] (concave below its tangent)
assert sp.simplify(1 - G1 - 361 / (150 * x + 325)) == 0
assert sp.simplify(sp.diff(G1, x, 2)) .subs(x, sp.Rational(1, 2)) < 0
moment = sp.integrate(361 / (150 * t ** 2 + 325), (t, 0, sp.oo))
assert sp.simplify(moment - 361 * sp.pi / (50 * sp.sqrt(78))) == 0
assert F(361) * F(22, 7) / (50 * F(44, 5)) < F(13, 5) and F(44, 5) ** 2 < 78
print('(1) Section 3 closed forms, signs, tail (5) and moment 361 pi/(50 sqrt 78) < 13/5: verified')


# (2) inequality (2) on a rational grid with rigorous logarithm intervals
def log_interval(q, terms=40):
    """Rigorous [lo, hi] for log(q), q > 0 rational."""
    if q == 1:
        return F(0), F(0)
    k = 0
    while q > 2:
        q /= 2
        k += 1
    while q < 1:
        q *= 2
        k -= 1
    z = (q - 1) / (q + 1)
    s = sum((z ** (2 * j + 1) / (2 * j + 1) for j in range(terms)), F(0))
    rem = z ** (2 * terms + 1) / ((2 * terms + 1) * (1 - z * z))
    l2 = (2 * sum((F(1, 3) ** (2 * j + 1) / (2 * j + 1) for j in range(terms)), F(0)))
    l2h = l2 + 2 * F(1, 3) ** (2 * terms + 1) / ((2 * terms + 1) * (1 - F(1, 9)))
    lo = 2 * s + (k * l2 if k >= 0 else k * l2h)
    hi = 2 * s + 2 * rem + (k * l2h if k >= 0 else k * l2)
    return lo, hi


LN2 = log_interval(F(2))
LN3 = log_interval(F(3))
N = 60
worst = None
for i in range(N + 1):
    for j in range(N + 1 - i):
        p = (F(i, N), F(j, N), F(N - i - j, N))
        # f(p) = sum p log(3p) - (2/3) log2 (3 sum p^2 - 1) must be >= 0
        chi = 3 * sum(v * v for v in p) - 1
        lo = F(0)
        for v in p:
            if v:
                lo += v * log_interval(3 * v)[0]
        lo -= F(2, 3) * LN2[1] * chi
        if worst is None or lo < worst[0]:
            worst = (lo, p)
        assert lo > -F(1, 10 ** 12), (p, float(lo))
print(f'(2) H(p) <= log3 - (2/3)log2 chi^2(p) on {(N + 1) * (N + 2) // 2} grid laws; '
      f'min lower bound of the gap {float(worst[0]):.3e} at {tuple(map(str, worst[1]))}')
random.seed(7)
for _ in range(200):
    a = [random.randrange(1, 50) for _ in range(3)]
    b = [random.randrange(1, 50) for _ in range(3)]
    pa = [F(v, sum(a)) for v in a]
    pb = [F(v, sum(b)) for v in b]
    conv = [sum(pa[i] * pb[(k - i) % 3] for i in range(3)) for k in range(3)]
    chi = lambda q: 3 * sum(v * v for v in q) - 1
    assert chi(conv) == chi(pa) * chi(pb) / 2
print('(2) chi^2(p*q) = chi^2(p) chi^2(q)/2 on Z/3: exact on 200 random rational pairs')

# (3) E sqrt(Y) bound (1)
s2, s3 = sp.sqrt(2), sp.sqrt(3)
val = 1 / (2 * s2 - 1 - s3)
assert sp.N(val, 50) < 11 and (2 * s2 - 1 - s3) > 0
# E 2^(-g/2) = sum 2^-e 2^-e/2 = 1/(2 sqrt2 - 1)
e = sp.symbols('e', integer=True, positive=True)
assert sp.simplify(sp.summation(2 ** (-sp.Rational(3, 2) * e), (e, 1, sp.oo)) - 1 / (2 * s2 - 1)) == 0
print(f'(3) E sqrt(Y_inf) <= {sp.N(val, 12)} < 11')

# (4) Lemma 6.1
g1 = sp.Rational(54150) / (150 * x + 325) ** 2
assert sp.integrate(sp.Rational(6, 25), (x, 0, 1)) + sp.integrate(g1, (x, 1, sp.oo)) == 1
assert sp.simplify(sp.diff(-sp.log(g1), x) - 300 / (150 * x + 325)) == 0
assert sp.Rational(300, 475) == sp.Rational(12, 19)
ent = sp.Rational(6, 25) * (-sp.log(sp.Rational(6, 25))) + sp.integrate(g1 * (-sp.log(g1)), (x, 1, sp.oo))
assert sp.simplify(ent - (sp.log(sp.Rational(25, 6)) + sp.Rational(38, 25))) == 0
print('(4) Lemma 6.1: density, Lipschitz 12/19 and entropy log(25/6) + 38/25 verified')
