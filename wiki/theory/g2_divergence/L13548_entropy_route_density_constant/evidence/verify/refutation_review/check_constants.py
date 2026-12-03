"""Exact checks of the constants, the closed forms and the scalar comparisons of claim L13548.

Reviewer's own program; it imports nothing from the frozen evidence.
Big integers and Fraction decide every inequality.  Sympy is used only for
symbolic identities (integrals and rational-function simplification); the
one floating-point grid search over the ternary simplex is labelled as a
diagnostic and decides nothing.
"""

from fractions import Fraction as F

import sympy as sp

FAILURES = []


def check(label, condition):
    print(('ok    ' if condition else 'FAIL  ') + label)
    if not condition:
        FAILURES.append(label)


def log_bracket(x, terms=60):
    """Rigorous bracket of log(x) for rational x > 0 by the atanh series of (x-1)/(x+1)."""
    z = (x - 1) / (x + 1)
    lower = 2 * sum((z**(2*j + 1) / (2*j + 1) for j in range(terms)), F(0))
    remainder = 2 * abs(z)**(2*terms + 1) / ((2*terms + 1) * (1 - z*z))
    if z >= 0:
        return lower, lower + remainder
    return lower - remainder, lower


# ---------------------------------------------------------------- constants
q = 3561250
N = 240000
Lam = 2 * 3**327501
K = N * (Lam + 1)
d_seed = 385000
p_seed = 33 * d_seed // 4
check('p = 33 d / 4 = 3176250 exactly and q = p + d', 4 * p_seed == 33 * d_seed and p_seed == 3176250 and q == p_seed + d_seed)

# The premise L13549 with b = 327500: its L is our Lambda, its A is Lambda + 1, its d is 2N, its K is ours.
b = 327500
check('L13549 constants: L = 2*3^(b+1) = Lambda, K = N(L+1), d = 2N = 480000, 1 <= q <= 3570000',
      2 * 3**(b + 1) == Lam and N * (2 * 3**(b + 1) + 1) == K and 2 * N == 480000 and 1 <= q <= 3570000)
check('K = 1440000 * 3^327500 + 240000', K == 1440000 * 3**327500 + 240000)
check('Lambda + 1 is odd (first routing pair has odd total)', (Lam + 1) % 2 == 1)

three_top = 3**327513
check('K + 10 < 3^327513 (exact big integers)', K + 10 < three_top)
check('3^327513 < 2^(2^19) (bit length of 3^327513 is at most 2^19)', three_top.bit_length() <= 2**19)
print('      bit length of 3^327513:', three_top.bit_length(), 'versus 2^19 =', 2**19)
check('(3^13 - 1440000) 3^6 > 240010', (3**13 - 1440000) * 3**6 > 240010)

# Delta = Lambda^N 3^-q 2^-K / (450 L).  Lambda^N 3^-q = 2^N 3^(327501 N - q).
exponent_three = 327501 * N - q
check('Lambda^N 3^-q / 3^480000 = 2^240000 3^78596198750', exponent_three - 480000 == 78596198750)

L_lo, L_hi = log_bracket(F(4, 3))
check('287682/10^6 < L = log(4/3) < 36/125', F(287682, 10**6) < L_lo and L_hi < F(36, 125))
# Delta 2^K = 2^N 3^(327501 N - q) / (450 L) > 1 > 2^-10, hence Delta > 2^(-K-10) > 2^(-3^327513).
check('450 L < 2^240000 3^(327501 N - q) (so Delta > 2^(-K) > 2^(-K-10))', 450 * L_hi < 2**10 and exponent_three > 0)
check('sup over kappa < 1/900 of 2 kappa / L equals 1/(450 L): 2/900 = 1/450', F(2, 900) == F(1, 450))
check('kappa_0 = 9/10000 < 1/900', F(9, 10000) < F(1, 900))
check('Delta > alpha(kappa_0)/(2L): 1/450 > 9/20000', F(1, 450) > F(9, 20000))
check('9/(20000 L) > 1/1024', F(9, 20000) / L_hi > F(1, 1024))

# Deadlines.
check('3/L < 10.46 and 1/L < 3.4881', 3 / L_lo < F(1046, 100) and 1 / L_lo < F(34881, 10000))
check('3.4881 (999/1000) L > 1 and 10.46 (999/1000) L > 3, from L > 287682/10^6',
      F(34881, 10000) * F(999, 1000) * F(287682, 10**6) > 1 and F(1046, 100) * F(999, 1000) * F(287682, 10**6) > 3)
log2_lo, log2_hi = log_bracket(F(2))
check('dyadic dilation at the critical clock: (3/L) log 2 >= 1', 3 * log2_lo / L_hi >= 1)
check('3^120 < 2^191 and 3^200 < 2^317', 3**120 < 2**191 and 3**200 < 2**317)
I_lo = F(191, 100) * log_bracket(F(182, 191))[0] - log_bracket(F(91, 100))[1]
check('lower-tail rate I(1.91) > 1/512', I_lo > F(1, 512))
print('      I(1.91) lower bound:', float(I_lo))

# ------------------------------------------------------------ closed forms
x, y, t, W, a_, Ls = sp.symbols('x y t W a L', positive=True)
G1 = sp.Rational(6, 25) * x
G2 = (150 * x - 36) / (150 * x + 325)
check('G is continuous with continuous derivative at 1',
      sp.simplify(G1.subs(x, 1) - G2.subs(x, 1)) == 0
      and sp.simplify(sp.diff(G1, x).subs(x, 1) - sp.diff(G2, x).subs(x, 1)) == 0)


# On 1/2 <= x <= 1: (2x-1)/3 in [0,1/3], 2x in [1,2].
RG_mid = sp.Rational(1, 2) * G1.subs(x, (2*x - 1) / 3) + sp.Rational(1, 2) * G2.subs(x, 2*x)
claimed_mid = -(2*x - 1) * (24*x - 31) / (25 * (12*x + 13))
check('(RG-G) on [1/2,1] equals the page formula', sp.simplify(RG_mid - G1 - claimed_mid) == 0)
# On 1 <= x <= 2: (2x-1)/3 in [1/3,1], 2x >= 2.
RG_low = sp.Rational(1, 2) * G1.subs(x, (2*x - 1) / 3) + sp.Rational(1, 2) * G2.subs(x, 2*x)
claimed_low = (144*x**3 - 504*x**2 + 428*x + 65) / (25 * (6*x + 13) * (12*x + 13))
check('(RG-G) on [1,2] equals the page formula', sp.simplify(RG_low - G2 - claimed_low) == 0)
cubic = 144*(1 + y)**3 - 504*(1 + y)**2 + 428*(1 + y) + 65
decomposed = 133*(1 - y)**3 + 251*y*(1 - y)**2 + 31*y**2*(1 - y) + 57*y**3
check('cubic numerator at x = 1 + y equals the page Bernstein form', sp.expand(cubic - decomposed) == 0)
# On x >= 2: (2x-1)/3 >= 1, 2x >= 4.
RG_high = sp.Rational(1, 2) * G2.subs(x, (2*x - 1) / 3) + sp.Rational(1, 2) * G2.subs(x, 2*x)
claimed_high = 361 * (8*x - 13) / (25 * (4*x + 11) * (6*x + 13) * (12*x + 13))
check('(RG-G) on [2,oo) equals the page formula', sp.simplify(RG_high - G2 - claimed_high) == 0)
check('RG - G = 0 on [0,1/2]', sp.simplify(sp.Rational(1, 2) * G1.subs(x, 2*x) - G1) == 0)
check('signs: 24x-31 <= -7 on [1/2,1] (increasing, value -7 at 1); 8x-13 >= 3 on [2,oo)',
      24 * 1 - 31 == -7 and 8 * 2 - 13 == 3)
check('on x >= 0 the rational branch is at most the linear one: 6x/25 - G2 = 36 (x-1)^2/(150x+325)',
      sp.simplify(G1 - G2 - 36 * (x - 1)**2 / (150 * x + 325)) == 0)
tail_integral = sp.integrate(361 / (150 * t**2 + 325), (t, 0, sp.oo))
check('integral of 361/(150 u^2 + 325) over u >= 0 equals 361 pi/(50 sqrt 78)',
      sp.simplify(tail_integral - 361 * sp.pi / (50 * sp.sqrt(78))) == 0)
check('361 (22/7) / (50 (44/5)) < 13/5 and (44/5)^2 < 78', 361 * F(22, 7) / (50 * F(44, 5)) < F(13, 5) and F(44, 5)**2 < 78)
moment = 1 / (2 * sp.sqrt(2) - 1 - sp.sqrt(3))
check('E sqrt(Y) series value 1/(2 sqrt2 - 1 - sqrt3) < 11 (sympy decides the sign)',
      sp.simplify(moment - 11) < 0 and sp.simplify(2 * sp.sqrt(2) - 1 - sp.sqrt(3)) > 0)

# Lemma 6.1: density g, its total mass, its entropy and Lipschitz constant.
g_low = sp.Rational(6, 25)
g_high = sp.Integer(54150) / (150 * y + 325)**2
check('g is a probability density', sp.simplify(g_low + sp.integrate(g_high, (y, 1, sp.oo)) - 1) == 0)
check('g is the derivative of G on both pieces', sp.simplify(sp.diff(G2, x).subs(x, y) - g_high) == 0)
entropy = g_low * sp.log(1 / g_low) + sp.integrate(-g_high * sp.log(g_high), (y, 1, sp.oo))
check('E[-log g(M)] = log(25/6) + 38/25', sp.simplify(sp.expand_log(entropy - sp.log(sp.Rational(25, 6)) - sp.Rational(38, 25), force=True)) == 0)
check('d/dy(-log g) = 300/(150y+325) <= 12/19 on y >= 1', sp.simplify(sp.diff(-sp.log(g_high), y) - 300 / (150*y + 325)) == 0
      and F(300, 475) == F(12, 19))
check('log 25 < 3219/1000 and 3219/1000 + 38/25 = 4739/1000',
      log_bracket(F(25))[1] < F(3219, 1000) and F(3219, 1000) + F(38, 25) == F(4739, 1000))

# Section 14: the renewal integrals.
a_val, b_val = sp.log(2), sp.log(3)
L_val = 2 * a_val - b_val
g_ren = sp.sqrt(L_val) / (2 * sp.sqrt(sp.pi)) * sp.exp(-L_val**3 * t**2 / (4 * a_val**2))
check('integral of g over R equals a/L', sp.simplify(sp.integrate(g_ren, (t, -sp.oo, sp.oo)) - a_val / L_val) == 0)
check('integral of g over (-oo,0] equals a/(2L)', sp.simplify(sp.integrate(g_ren, (t, -sp.oo, 0)) - a_val / (2 * L_val)) == 0)
check('phase mean: integral_0^{W/a} e^{-a t} dt = (1-e^{-W})/a',
      sp.simplify(sp.integrate(sp.exp(-a_ * t), (t, 0, W / a_)) - (1 - sp.exp(-W)) / a_) == 0)
check('L + a + b = 3a (ordinary clock 3u/L)', sp.simplify(L_val + a_val + b_val - 3 * a_val) == 0)
# The Gaussian approximation: (4 pi k)^(-1/2) at k = u/L and exponent (L t sqrt(u)/a)^2/(4u/L).
u_s = sp.symbols('u', positive=True)
check('local-limit exponent (s-2k)^2/(4k) -> L^3 t^2/(4 a^2)',
      sp.simplify(((Ls * t * sp.sqrt(u_s) / a_)**2 / (4 * u_s / Ls)) - Ls**3 * t**2 / (4 * a_**2)) == 0)

# Section 2, inequality (2): sharp ternary entropy envelope along its extremal curve.
c_const = sp.Rational(2, 3) * sp.log(2)
xs = sp.symbols('xs', positive=True)
phi = xs * sp.log(3 * xs) + (1 - xs) * sp.log(3 * (1 - xs) / 2) - c_const * (3 * (xs**2 + (1 - xs)**2 / 2) - 1)
dphi = sp.diff(phi, xs)
claimed = sp.log(2 * xs / (1 - xs)) - 6 * sp.log(2) * (xs - sp.Rational(1, 3))
check('derivative along (x,(1-x)/2,(1-x)/2) equals the page formula',
      sp.simplify(sp.expand_log(dphi - claimed, force=True)) == 0)
check('its zeros include 1/3, 1/2, 2/3', all(sp.simplify(claimed.subs(xs, v)) == 0 for v in (sp.Rational(1, 3), sp.Rational(1, 2), sp.Rational(2, 3))))
check('the extremal value at x = 2/3 is exactly zero (inequality (2) is tight there)', sp.simplify(phi.subs(xs, sp.Rational(2, 3))) == 0)
# Diagnostic only: grid over the simplex in floating point.
import math
worst = None
steps = 600
for i in range(steps + 1):
    for j in range(steps + 1 - i):
        p = (i / steps, j / steps, (steps - i - j) / steps)
        H = -sum(v * math.log(v) for v in p if v > 0)
        k = 0.5 * (3 * sum(v * v for v in p) - 1)
        slack = math.log(3) - (4 / 3) * math.log(2) * k - H
        if worst is None or slack < worst[0]:
            worst = (slack, p)
print('      diagnostic: least slack of (2) on a 600-grid of the simplex:', worst)

# Section 5: the rate function and its second derivative; Section 8: psi''.
aa = sp.symbols('aa', positive=True)
I_rate = aa * sp.log(2 * (aa - 1) / aa) - sp.log(aa - 1)
legendre = (aa - 1) * sp.log(2 * (aa - 1) / aa) + sp.log(2 / aa)
check('page rate I(a) equals the Legendre transform of log E e^{tg}', sp.simplify(sp.expand_log(I_rate - legendre, force=True)) == 0)
check("I''(a) = 1/(a(a-1)), I(2) = I'(2) = 0", sp.simplify(sp.diff(I_rate, aa, 2) - 1 / (aa * (aa - 1))) == 0
      and sp.simplify(I_rate.subs(aa, 2)) == 0 and sp.simplify(sp.diff(I_rate, aa).subs(aa, 2)) == 0)
tt = sp.symbols('tt', real=True)
psi = -tt - sp.log(2 - sp.exp(tt))
check("psi'' = 2e^t/(2-e^t)^2", sp.simplify(sp.diff(psi, tt, 2) - 2 * sp.exp(tt) / (2 - sp.exp(tt))**2) == 0)
# psi'' is increasing on |t| <= 1/4; bound its value at 1/4 using e^(1/4) < 1.2841.
e_quarter_hi = F(12841, 10000)
check('e^(1/4) < 1.2841 (Taylor with remainder) and 2 e^(1/4)/(2 - e^(1/4))^2 < 6',
      sum((F(1, 4)**k / math.factorial(k) for k in range(12)), F(0)) + F(1, 10**12) < e_quarter_hi
      and 2 * e_quarter_hi / (2 - e_quarter_hi)**2 < 6)

print()
print('FAILURES:', FAILURES if FAILURES else 'none')
raise SystemExit(1 if FAILURES else 0)
