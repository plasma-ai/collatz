"""Grader's check of the scalar constants of Sections 8 and 10 to 13 by a second route.

Logarithms and exponentials come from Python's decimal module at 60 digits
(ln and exp are correctly rounded there), and every comparison keeps a margin
of 10^-40 against rounding; integer facts are exact.  This differs from the
reviewer's atanh-series bounds and from the author's 7/10 and 287682/10^6
bounds.  It checks: the two clock residuals and the derivation of the page's
constants 2886523/2000000 and R_0; the coefficients 27/100 and 729/10^6; the
census constants (60) and (61); the elementary proof of Lau's Lemma 15.7 first
inequality (finding F4) and the mask bound (54); the late tails of (37); the
persistence of the width envelope (36); the seed margin (39); the constants K and
D_all; and the decimal rendering of the rejection sum (finding F6).
Usage: python constants_check.py
"""

from decimal import Decimal as Dec, getcontext
from fractions import Fraction as F
from math import factorial, isqrt

getcontext().prec = 60
EPS = Dec(10) ** -40


def dec(x):
    return Dec(x.numerator) / Dec(x.denominator) if isinstance(x, F) else Dec(x)


def ln(x):
    return dec(x).ln()


def check(label, value, bound):
    """Require value > bound + EPS (both Decimal) and print the margin."""
    assert value > bound + EPS, (label, value, bound)
    print(f'{label}: {float(value):.10g} > {float(bound):.10g}  (margin {float(value - bound):.4g})')


LN2, LN3 = ln(2), ln(3)
LOG2_3 = LN3 / LN2

# ---- clocks (Section 12)
L = ln(F(4, 3))
c_step = ln(3 + F(1, 4096))
c_gain = 2 * LN2 - c_step
needed_s = (1 + dec(F(729, 10 ** 6)) * dec(F(100, 27))) / c_gain
check('S-clock: 3.4881 against the needed (1 + 0.0027)/c_gain', Dec('3.4881'), needed_s)
residual = Dec('10.46') * LN2 - 1 - Dec('3.4881') * ln(6 + F(1, 2048))
check('ordinary clock residual 10.46 log2 - 1 - 3.4881 log(6 + 1/2048) against 10^-4', residual, Dec('0.0001'))
assert F(1046, 100) - F(34881, 10000) - F(34881, 10000) * F(317, 200) == F(2886523, 2000000)
R0 = F(693147180, 10 ** 9) * F(2886523, 2000000) - F(34881, 10000) / 12288 - 1
assert R0 == F(43510569153, 400000000000000) and R0 > F(1, 10000)
check('page form R_0 is a lower bound of the residual', residual, dec(R0))
check('log2 3 < 317/200', dec(F(317, 200)), LOG2_3)
check('log(1 + 1/12288) < 1/12288', dec(F(1, 12288)), ln(1 + F(1, 12288)))
check('log(4/3) > 287682/10^6', L, dec(F(287682, 10 ** 6)))
coef67 = F(287682, 10 ** 6) - F(7, 10) / 25000 - F(23, 1000) * F(7, 10) - F(23, 100) * F(7, 10) / 385000
check('(67) coefficient on T', dec(coef67), dec(F(27, 100)))
assert F(7, 10) / 25000 + F(7, 10) / 1000 + F(1, 10 ** 6) == F(729, 10 ** 6)
check('(67) s > t_1 at T = d', dec((F(287682, 10 ** 6) - F(7, 10) / 25000 - F(23, 100) * F(7, 10)) * 385000),
      dec(3 * F(7, 10)))
check('log 2 < 7/10', dec(F(7, 10)), LN2)

# ---- census (Section 11)
assert 7 * (F(1, 2 ** 13) + F(1, 2 ** 9)) == F(119, 8192) < F(1, 64)
assert 44 < 49 and F(1, 40) - F(1, 64) > F(1, 128) and F(3, 32768) > F(1, 2 ** 14)
# (61): n <= (2^160 t)^(1/6) + 1 < 2^28 t^(1/6); log n < 20(1 + log t);
# sqrt(n log n) < 2^14 sqrt(20) t^(1/12) sqrt(f); f <= 30 t^(1/30); 1/12 + 1/60 = 1/10.
check('2^(160/6) + 1 < 2^28', Dec(2) ** 28, Dec(2) ** (Dec(160) / 6) + 1)
check('28 log 2 < 20', Dec(20), 28 * LN2)
assert F(1, 12) + F(1, 60) == F(1, 10)
check('(61) constant 2^(32+14) sqrt(20) sqrt(30) < 2^52', Dec(2) ** 52, Dec(2) ** 46 * Dec(20).sqrt() * Dec(30).sqrt())

# ---- F4: Lau 15.7 first inequality from the two endpoints, and the mask bound (54)
assert (F(1, 50)) ** 2 / (12 * F(8, 5)) == F(1, 48000)
check('max_delta 2 exp(-delta/48000) delta^6 < 2^104', Dec(2) ** 104, 2 * Dec(-6).exp() * Dec(6 * 48000) ** 6)
assert 2 ** 104 < 2 ** 116
assert F(1, 200) ** 2 / (4 * F(8, 5)) == F(1, 256000) and F(1, 256000) > F(1, 2560000)
assert 4 * factorial(7) * 2560000 ** 7 < 2 ** 164 and 2 ** 116 + 2 ** 164 < 2 ** 165

# ---- late tails of (37), j >= 320, d = 385000, h = 11/10
d = 385000
h = F(11, 10)
assert d ** 3 > 2 ** 55 and d ** 19 > 2 ** 340
mix_first = 2 * Dec(320) ** Dec('0.25') * dec(h) ** -880
mix_ratio = (Dec(321) / 320) ** Dec('0.25') * dec(h) ** Dec('-2.75')
rej_first = Dec(2) ** -8 * Dec(320) ** Dec('0.25') * dec(h) ** -224
rej_ratio = (Dec(321) / 320) ** Dec('0.25') * dec(h) ** Dec('-0.7')
late = mix_first / (1 - mix_ratio) + rej_first / (1 - rej_ratio)
check('late tail of (37) below 2^-28', Dec(2) ** -28, late)

# ---- persistence of (36): V_(j+1) <= 34001 sqrt(j+1) h^((j+1)/2) for j >= 320
check('sqrt(11/10) > 1.0488', dec(h).sqrt(), Dec('1.0488'))
check('34001 * 0.0488 > 1501', Dec(34001) * Dec('0.0488'), Dec(1501))
check('ceil(log2 delta_j) <= 21 + j/7: log2(750^2) + 1 < 21', Dec(21), Dec(750 ** 2).ln() / LN2 + 1)
assert h ** 7 < 2 and 21 + F(320, 7) < F(320, 4) and d + 10 < 750 ** 2

# ---- seed (39)
assert F(89, 50) - F(1, 2 ** 18) > F(16, 9) and F(580942593925936926324790140478170, 2 ** 108) > F(89, 50)
print(f'(39) margin eta_22 - 2^-18 - 16/9 >= {float(F(89, 50) - F(1, 2 ** 18) - F(16, 9)):.6f}; '
      f'4/3 - 13/10 = {F(4, 3) - F(13, 10)} > 31/1000')

# ---- K and D_all (Section 13)
b, N, qmax = 327500, 240000, 3570000
m = 2 * N
K = N * (2 * 3 ** (b + 1) + 1)
E_all = 71 + 21 * K // 10
assert K % 10 == 0 and K < 3 ** 327513 and K > 2 ** 100
assert K - 2 * m > 4 * 3176250 + m and K > 20002 * m
assert E_all - 5 > 2 ** 100 + K
assert N * (b + 1) - (qmax + m) > 1
assert E_all.bit_length() <= 2 ** 19
print(f'K has {K.bit_length()} bits, log2 D_all = {E_all.bit_length()}-bit integer <= 2^19 bits, '
      f'so D_all < 2^(2^(2^19)); onset, seed and count gates hold')

# ---- F6: the rejection sum of Section 8 with the author's rounding rule
SQ = 1 << 80


def width(z):
    n = 16 * z * (z - 1).bit_length()
    r = isqrt(n)
    return r + (r * r < n)


def sqrt_up(x):
    n = -(-x.numerator * SQ * SQ // x.denominator)
    r = isqrt(n)
    return F(r + (r * r < n), SQ)


delta, V, rej = d, width(33 * d // 4), F(0)
for j in range(320):
    rej += sqrt_up(F(97, 128) * (2 * V + 1) * F(2, 1 << (40 * (delta - 1).bit_length() // 21)))
    V += width(delta)
    delta += -(-delta // 10)
print(f'rejection sum (Section 8, j < 320) = {dec(rej):.20f}')
print('all checks pass')
