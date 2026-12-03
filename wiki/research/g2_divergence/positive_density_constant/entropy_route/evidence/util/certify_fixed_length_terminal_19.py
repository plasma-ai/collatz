"""Exact terminal, census, and clock gates for fixed-length prefixes.

Inputs proved by certify_fixed_length_startup_385000.py:
  D=385000, P=33D/4; initial mass>16/9; total root loss<13/10;
  H_j=(97/128)(2 W_j+1), with W_j the sum of degree half-widths.
The continuous-reference certificate gives E(m)<=2^96*m^-6.
Sections 10 to 14 use these gates; importing the module runs them.
All comparisons here are integer or rational comparisons.
"""

from fractions import Fraction as F
from math import factorial, isqrt
from util.require import require

D = 385_000
P = 33 * D // 4
q = P + D
h = F(11, 10)
J = 512


def log_lower_from_ratio(z, terms=24):
    # log((1+z)/(1-z)) has this positive atanh expansion.
    return 2 * sum((z**(2*i+1) / (2*i+1) for i in range(terms)), F(0))


require(log_lower_from_ratio(F(1, 7)) > F(287682, 10**6))
require(log_lower_from_ratio(F(1, 3)) > F(693147180, 10**9))
require(sum((F(7, 10)**i / factorial(i) for i in range(5)), F(0)) > 2)
require(3**200 < 2**317)
require(4**12 < 2**5 * 3**12)


def width(z):
    n = 16 * z * (z - 1).bit_length()
    r = isqrt(n)
    return r + (r * r < n)


def physical_tail(z):
    return F(2, 1 << (40 * (z - 1).bit_length() // 21))


# Initial conditional mean and the independently certified root loss.
initial = F(89, 50) - F(1, 2**18)
require(initial > F(4, 3)**2)
require(F(4, 3) - F(13, 10) == F(1, 30) > F(31, 1000))

# The exact schedule and global source-height gates before J.
delta, S, W = D, P, width(P)
for j in range(J):
    # All prefix sources at a root t1>=16^P exceed16^delta.
    require(4 * P + F(83, 200) * S - W - 1 >= 4 * delta)
    next_delta = delta + (delta + 9) // 10
    S += delta
    W += width(delta)
    delta = next_delta
require(S >= F(999, 100) * delta)
require((F(999, 100) + 1) * D >= F(999, 100) * (h * D + 1))

# Global late width envelope W_j<=34001 sqrt(j) h^(j/2), j>=320.
require(h**7 < 2 and h**8 > 2)
require(F(22, 21)**2 < h)
require(D + 10 < 750**2)
require(21 + F(320, 7) < F(320, 4))
require(width(P)**2 < 2500**2 * 320)
require(h**320 > 320)
require(F(321, 320) < h)
require(F(97, 128) * (2 * 34001 + 1) < 2**16)
require(2 * 34001 + 2 < 2**18)

# Stronger late width gates at J persist because (j+1)/j<h.
for multiplier in (1000, 25000):
    require((multiplier * 34001)**2 * J < D**2 * h**J)
require(F(J + 1, J) < h)
# Thus W_j<=delta_j/1000 and W_j<=T/25000 for allj>=J.

# Late global source heights: S>=10delta-(7/4)D-10j and W<=delta/10.
# Use delta>=D(1+j/10), checking the resulting intercept and slope.
require(F(1, 20) * D + 4 * P - F(83, 200) * F(7, 4) * D - 1 > 0)
require(F(1, 200) * D - F(83, 20) > 0)
require(F(12, 5) * D > 12)  # all intermediate inverse values exceed4096

# Terminal precisionQ<=2.6delta fits the prefix histogram.
terminal_gap = F(83, 200) * F(999, 100) - F(13, 5) * F(317, 200)
require(terminal_gap == F(497, 20000))
require((terminal_gap - F(1, 1000)) * D > 8)

# Source spread is at most2^(2W+1), so Nshift<=2W+2.
# For overlap, local width<=1501sqrt(j)h^(j/2), so
# local_width+2W+1 <=70000sqrt(j)h^(j/2) <=delta/100.
require(1501 + 2 * 34001 + 1 < 70000)
require((100 * 70000)**2 * J < D**2 * h**J)
overlap = F(229, 1000) * (1 + h) - F(5, 12) * h
require(overlap == F(677, 30000))
require((overlap - F(1, 100)) * D > F(101, 12))

# Upper reachable endpoints at J have logarithmic height below5delta_J.
require(D + 10 < 2**20)
require(J < 7 * 74)
require(F(5, 12) * 11 + F(1, 10) + F(23, 100) < 5)
require(5 * 2**94 < 2**97 < 2**100)

# Keep the tightened terminal mask: total omission<=2^165delta^-6+cap.
require(4 * factorial(7) * 2_560_000**7 < 2**164)
require(2**116 + 2**164 < 2**165)
require(2**50 + 2**83 < 2**84)
require(D > 2**18)
# sqrt(H*N)<=2W+2<2^18sqrt(j)h^(j/2).
# Root error <=2^48sqrt(j)h^(-5j/2)
#              +2^-22sqrt(j)(h^(1/2)*2^-1/8)^j.
require(F(J + 1, J) < h**5)
require(F(J + 1, J)**4 * h**4 < 2)
require(J < 2**10)
require(J == 8 * 64)
require(J // 2 < 7 * 37)
terminal_error = F(1, 2**107) + F(1, 2**44)
require(terminal_error < F(1, 2**43))
require(F(31, 1000) - terminal_error > F(1, 40))

# Census stays unchanged, but uses the surviving root mass above1/40.
require(F(119, 8192) < F(1, 64))
require(F(1, 40) - F(1, 64) > F(1, 128))
require(F(3, 2) * F(1, 128)**2 > F(1, 2**14))
# B<2^52 t1^(11/10) therefore gives local count>2^-66 t1^-21/10 X.

# Original clock constants, with fixed-prefix degree errorW instead of
# the sloped-block error and with no per-block rounding loss.
L_lower = F(287682, 10**6)
log_two_upper = F(7, 10)
source_coefficient = L_lower - log_two_upper / 25000 \
    - F(23, 1000) * log_two_upper - F(23, 100) * log_two_upper / D
require(source_coefficient > F(27, 100))
require(4 * P > F(23, 100) * D + 3)
require(4 * P - F(D, 100) > 2)
require(F(1, 100) * log_two_upper / D < F(1, 10**6))
clock_error = log_two_upper / 25000 + F(701, 10**6)
require(clock_error == F(729, 10**6))
accelerated = F(34881, 10000)
acc_residual = F(27, 100) * accelerated * (L_lower - F(1, 12288)) \
    - F(27, 100) - clock_error
require(acc_residual > 0)
ordinary_residual = F(693147180, 10**9) * F(2886523, 2000000) \
    - accelerated / 12288 - 1
require(ordinary_residual > 0)
require(F(1046, 100) - accelerated - accelerated * F(317, 200) == F(2886523, 2000000))

# Fixed-total routing parameters, separately certified by the Vandehey checker.
qmax = 3_570_000
blocks = 240_000
b = 327_500
bridge_length = 2*blocks
alphabet = 2*3**(b+1)
bridge_degree = blocks*(alphabet+1)
require(q == 3_561_250 and q <= qmax)
require(bridge_degree < 3**(b+13))
require(bridge_degree > 2**100)
require(bridge_degree > 4*P + 3*bridge_length)
require(bridge_degree > 20_002*bridge_length)
# Fourier inversion gives more than 3^-H at every unit, so there are
# at least alphabet^blocks*3^-H routing words.  This is greater than two.
# The exponent lower bound avoids constructing alphabet^blocks.
require(blocks*(b+1) - (qmax+2*blocks) > 1)

# Every legal inverse gap e has source >=2^(e-2)*target, including an
# even initial target; integrality forces 2^e*target>=4.  Thus
# log(t1/t)>=(bridge_degree-2*bridge_length)log2.
# c_gain<log2, so the accelerated seed terms are absorbed by this reserve.
require(bridge_degree - 2*bridge_length > 4*P + bridge_length)

# The counted terminal source is larger than the favorable seed.
# This uses only T>=D, V<=T/25000, and r_delta<=.23*T.
require((L_lower-log_two_upper/F(25000)-F(23,100)*log_two_upper)*D \
       > 3*log_two_upper)
# Hence log(s/t)>log(t1/t)>10000*bridge_length.
# The ordinary bridge contributes the extra bridge_length*c_gain,
# with c_gain<1; the residual below absorbs it.
require(ordinary_residual > F(1, 10_000))
require(F(1, 2)*(bridge_degree-2*bridge_length) > 10_000*bridge_length)

# Local count remains2^-66*t1^-21/10*X.  The all-scale denominator is
# D_all=2^[71+(21/10)*bridge_degree].
all_scale_exponent = F(71)+F(21,10)*bridge_degree
require(all_scale_exponent > 5+2**100+bridge_degree)
require(all_scale_exponent < 3*bridge_degree < 3**(b+14))
require(F(317,200)*(b+14) < 2**19)
# A single routing word transports kappa by3^bridge_length*2^-degree.
# The independent joint renewal consumer therefore gives asymptotic
# density >2^(-bridge_degree-10), and the same clean tower19 bound.
require(F(9,10000)/(2*F(36,125)) > F(1,2**10))
require(bridge_degree+10 < 3**(b+13))
require(F(317,200)*(b+13) < 2**19)
