"""Reviewer's exact re-check of the scalar gates of Sections 8 and 10 to 13.

Written from the page text.  Logarithms come from the reviewer's own atanh
series with explicit remainders (not the author's 0.7 / 287682e-6 bounds),
so the clock residuals are checked in their own form.  The schedule gates are
evaluated exactly for every generation j < 3000 (the author's code stops at
320 or 512 and argues analytically beyond).
"""

from fractions import Fraction as F
from math import isqrt


def atanh(z, terms=400):
    s = sum((z ** (2 * k + 1) / (2 * k + 1) for k in range(terms)), F(0))
    rem = z ** (2 * terms + 1) / ((2 * terms + 1) * (1 - z * z))
    return s, s + rem


def log_ratio(num, den, terms=60):
    """Rigorous bounds for log(num/den), num/den in [1, 2]: log x = 2 atanh((x-1)/(x+1))."""
    x = F(num, den)
    lo, hi = atanh((x - 1) / (x + 1), terms)
    return 2 * lo, 2 * hi


a, b = atanh(F(1, 3))
c, d_ = atanh(F(1, 5))
LN2 = (2 * a, 2 * b)
LN3 = (2 * a + 2 * c, 2 * b + 2 * d_)
LOG2_3 = (LN3[0] / LN2[1], LN3[1] / LN2[0])
SHIFT = 1400
L23_LO = LOG2_3[0].numerator * (1 << SHIFT) // LOG2_3[0].denominator
L23_HI = -(-LOG2_3[1].numerator * (1 << SHIFT) // LOG2_3[1].denominator)


def B0(n):
    if n == 0:
        return 0
    lo, hi = (n * L23_LO) >> SHIFT, (n * L23_HI) >> SHIFT
    assert lo == hi, n
    return lo + 1


def width(z):
    n = 16 * z * (z - 1).bit_length()
    s = isqrt(n)
    return s + (s * s < n)


def radius(z):
    ell = 3 * z // 5
    return 2 * ell - B0(ell) - 2 * (-(-z // 100))


# ---------------------------------------------------------------- constants
d, p = 385000, 3176250
q = p + d
b_br, N_br = 327500, 240000
Lam = 2 * 3 ** (b_br + 1)
m = 2 * N_br
K = N_br * (Lam + 1)
H = q + m
assert 4 * p == 33 * d and q == 3561250 and q <= 3570000
assert K < 3 ** 327513 and K > 2 ** 100
assert K > 4 * p + 3 * m and K > 20002 * m
assert K - 2 * m > 4 * p + m
# Lambda^N 3^-H > 2:  Lambda^N = 2^N 3^(N(b+1)), and N(b+1) - H > 0.
assert N_br * (b_br + 1) - H > 1
assert K % 10 == 0
E_all = 71 + 21 * K // 10                      # D_all = 2^E_all
assert E_all > 5 + 2 ** 100 + K                 # onset of Section 13
assert E_all < 3 * K < 3 ** 327514
assert E_all < 2 ** (2 ** 19)                   # D_all < 2^(2^(2^19)), exact integer comparison
print('constants: K has', K.bit_length(), 'bits; log2 D_all has', E_all.bit_length(),
      'bits < 2^19 + 1 = 524289 bits; all scalar seed and tower gates hold')

# ---------------------------------------------------------------- clocks
L = log_ratio(4, 3)
cstep = (LN3[0] + log_ratio(12289, 12288)[0], LN3[1] + log_ratio(12289, 12288)[1])
cgain = (2 * LN2[0] - cstep[1], 2 * LN2[1] - cstep[0])
# (67): coefficient of T in log(s/t), with log 2 itself instead of 7/10.
coef67 = L[0] - LN2[1] / 25000 - F(23, 1000) * LN2[1] - F(23, 100) * LN2[1] / d
assert coef67 > F(27, 100)
# s > t1: (L - log2/25000 - 0.23 log2) T - 3 log 2 > 0 with T >= d.
assert (L[0] - LN2[1] / 25000 - F(23, 100) * LN2[1]) * d > 3 * LN2[1]
# (68): extra coefficient (log2/25000 + log2/1000) T + (j/100) log2, j <= T/d.
kappa = LN2[1] / 25000 + LN2[1] / 1000 + LN2[1] / (100 * d)
assert kappa < F(729, 10 ** 6)
# Accelerated clock: n+m <= (1 + kappa*100/27) log(s/t) / c_gain <= 3.4881 log(s/t).
acc_needed = (1 + F(729, 10 ** 6) * F(100, 27)) / cgain[0]
assert acc_needed < F(34881, 10000)
# Ordinary clock: (n+m+A+K) log2 <= log(s/t)(1 + 3.4881(log2 + c_step)) + m c_gain,
# and m c_gain < 1e-4 log(s/t) because log(s/t) > (K-2m) log 2 > 10^4 m.
residual = F(1046, 100) * LN2[0] - 1 - F(34881, 10000) * (LN2[1] + cstep[1])
assert residual > F(1, 10000)
assert (K - 2 * m) * LN2[0] > 10000 * m and cgain[1] < 1
print(f'clocks: accelerated needs {float(acc_needed):.6f} <= 3.4881 '
      f'(margin {float(F(34881, 10000) - acc_needed):.2e}); ordinary residual '
      f'{float(residual):.3e} > 1e-4')
# For comparison: the bare asymptotic constants 1/L and 3/L.
print(f'  1/L = {float(1 / L[0]):.6f}, 3/L-type ordinary constant 1/log2 + (1/L)(1+log2(3)) '
      f'= {float(1 / LN2[0] + (1 / L[0]) * (1 + LOG2_3[1])):.6f}')

# ---------------------------------------------------------------- census (11.2)
assert 7 * (F(1, 2 ** 13) + F(1, 2 ** 9)) == F(119, 8192) < F(1, 64)
assert F(1, 40) - F(1, 64) > F(1, 128)
assert F(3, 2) * F(1, 128) ** 2 > F(1, 2 ** 14)
assert 44 * 1 < 49                                   # sqrt(44) < 7
# (61): B = 2^32 t1 sqrt(n log n) < 2^52 t1^(11/10), checked on t1 = 2^k (k <= 4000)
import math


def iroot_ceil(a, k):
    """Least integer n with n^k >= a (a >= 1), by bisection."""
    lo, hi = 1, 1 << (a.bit_length() // k + 1)
    while lo < hi:
        mid = (lo + hi) // 2
        if mid ** k >= a:
            hi = mid
        else:
            lo = mid + 1
    return lo

worst = -1e9
for k in range(0, 4001, 7):
    # n = ceil((2^160 2^k)^(1/6)) = ceil(2^((160+k)/6))
    e = 160 + k
    n = iroot_ceil(1 << e, 6)
    assert n ** 6 >= (1 << e) > (n - 1) ** 6
    log2B = 32 + k + 0.5 * (math.log2(n) + math.log2(math.log(n)))
    worst = max(worst, log2B - (52 + 1.1 * k))
assert worst < -3
print(f'census: (60) and the B envelope (61) hold; max log2(B / 2^52 t1^1.1) on samples = {worst:.2f}')

# ---------------------------------------------------------------- schedule gates
delta, S, V = d, p, width(p)
assert F(83, 200) * p - width(p) - d - 1 > 8          # initial block suppresses the suffix
least33 = None
for j in range(3000):
    nd = delta + -(-delta // 10)
    g33 = F(83, 200) * S - V - F(317, 200) * (delta + nd)
    assert g33 > 8, j
    least33 = g33 if least33 is None else min(least33, g33)
    # (49): global source height 4p + (83/200) S_j - V_j - 1 >= 4 delta_j
    assert 4 * p + F(83, 200) * S - V - 1 >= 4 * delta, j
    # w(z) <= z/25 for the regular scale
    assert 25 * width(delta) <= delta
    if j >= 320:
        assert V ** 2 <= 34001 ** 2 * j * F(11, 10) ** j, j            # (36)
        assert S >= F(999, 100) * delta and 10 * V <= delta
    if j >= 512:
        r0, r1 = radius(delta), radius(nd)
        assert S >= F(999, 100) * delta and 1000 * V <= delta and 25000 * V <= delta  # (50)
        # Integer forms with log2 3 in [L23_LO, L23_HI] / 2^SHIFT.
        one = 1 << SHIFT
        # overlap: r_j + r_{j+1} - delta_{j+1} log2(4/3) > w(delta_j) + 2 V_j + 1
        assert (r0 + r1) * one - nd * (2 * one - L23_LO) > (width(delta) + 2 * V + 1) * one, j
        assert 2 * r0 > 2 * V + 1                                        # nonempty window
        # terminal packing at Q = d+ + k_j: Q log2 3 - S log2(4/3) + V < -8
        Q = delta + 3 * delta // 5 + delta
        assert Q * L23_HI - S * (2 * one - L23_HI) + V * one < -8 * one, j
        # mask: R_j + 1 <= delta/200
        assert 200 * (80 + j // 4 + 1) <= delta
        # (52): X > 3^delta from log2 X > (4 + 83/200 - 23/100) delta - 2
        assert ((800 + 83 - 46) * delta - 400) * one > 200 * delta * L23_HI
    if j == 512:
        # upper endpoint height at J: log2(4/3)(S+delta) + V + r < 5 delta < 2^97
        one = 1 << SHIFT
        assert (S + delta) * (2 * one - L23_LO) + (V + radius(delta)) * one < 5 * delta * one
        assert 5 * delta < 2 ** 97
        print(f'J=512: delta_J ~ 2^{delta.bit_length() - 1}, upper-endpoint height < 2^{(5 * delta).bit_length()}')
    S += delta
    V += width(delta)
    delta = nd
print(f'schedule gates (33), (49), (36), (50), overlap, terminal packing, mask and (52) hold for every j < 3000;'
      f' least packing margin {least33} = {float(least33)}')
# w(z) <= z/25 on [d, 4d] exhaustively (the analytic argument covers the rest)
assert all(25 * width(z) <= z for z in range(d, 4 * d))
print('w(z) <= z/25 for every d <= z < 4d')
