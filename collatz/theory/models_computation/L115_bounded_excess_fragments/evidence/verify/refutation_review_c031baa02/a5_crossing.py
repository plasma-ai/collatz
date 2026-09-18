"""Attack A5 (part 1): the crossing predicate P(J), the constants, the
E0 = 12 incompatibility, and a floating cross-check of where the
crossing must lie.

P(J): c u^J >= 2 vhat^(2J), c = (10/19)^512, u = 19/20, vhat = 483/500.
"""

from fractions import Fraction
from math import log10

c = Fraction(10, 19) ** 512
u = Fraction(19, 20)
vhat = Fraction(483, 500)


def P_frac(J):
    return c * u ** J >= 2 * vhat ** (2 * J)


def P_int(J):
    return 19 ** J * 10 ** 512 * 500 ** (2 * J) >= 2 * 20 ** J * 19 ** 512 * 483 ** (2 * J)


# (a) integer form == rational form at several J
for J in (1, 100, 18000, 18408, 18409, 18410, 20000):
    assert P_frac(J) == P_int(J), J
print('integer form agrees with the rational form at sampled J: True')

# (b) the crossing by an independent monotone search (no binary search
# from the author's J1): scan from a float estimate outward
est = (512 * log10(19 / 10) + log10(2)) / (log10(19 / 20) - 2 * log10(483 / 500))
print(f'float estimate of the zero of log-ratio: J* ~ {est:.2f}')
J = int(est) - 30
while not P_int(J):
    J += 1
J1 = J
print(f'first J with P(J) by upward scan from {int(est)-30}: {J1}')
print('P(J1-1) false, P(J1) true, P(J1+1) true:',
      (not P_int(J1 - 1), P_int(J1), P_int(J1 + 1)))

# (c) monotonicity driver and vhat derivation
print('19*500^2 =', 19 * 500 ** 2, ' 20*483^2 =', 20 * 483 ** 2,
      ' ratio>1:', 19 * 500 ** 2 > 20 * 483 ** 2)
R = Fraction(65 ** 65, 24 ** 24 * 41 ** 41)
print('R < (1932/1000)^65:', R < Fraction(1932, 1000) ** 65,
      '; R > (19319/10000)^65:', R > Fraction(19319, 10000) ** 65)
print('vhat = 483/500 == 966/1000 == (1932/1000)/2:',
      vhat == Fraction(966, 1000) == Fraction(1932, 1000) / 2)
print('c u^J == (19/10)^(J-512) / 2^J at J=777:',
      c * u ** 777 == Fraction(19, 10) ** (777 - 512) / 2 ** 777)

# (d) the share exponent algebra: for j-1 >= J and 1 < num/den < 2,
#   (2den/num)^512 (num/den)^(j-1) / (2^j (c/2) u^J / J)
#   <= (2den/num)^512 (19/10)^512 J (10 num / (19 den))^J
# check the identity for the exact j - 1 = J case symbolically via Fractions
for num, den in ((7, 4), (28, 15), (17, 9), (243, 128)):
    J = 20000
    j = J + 1
    lhs = (Fraction(2 * den, num) ** 512 * Fraction(num, den) ** (j - 1)
           / (Fraction(2) ** j * (c / 2) * u ** J / J))
    rhs = Fraction(2 * den, num) ** 512 * Fraction(19, 10) ** 512 * J * Fraction(10 * num, 19 * den) ** J
    assert lhs == rhs, (num, den)
    # and for j - 1 > J the lhs is smaller (num/(2den) < 1)
    j = J + 700
    lhs2 = (Fraction(2 * den, num) ** 512 * Fraction(num, den) ** (j - 1)
            / (Fraction(2) ** j * (c / 2) * u ** J / J))
    assert lhs2 < rhs
    assert 10 * num < 19 * den
print('share algebra: equality at j-1 = J, strict below for j-1 > J, '
      'base < 1, all four certified cells: True')

# (e) E0 = 12 incompatibility, all-k form: if S(k) >= (19/10)^(k-512)
# for all k and S(k) <= (2den/num)^L (num/den)^k for all k with
# num/den < 19/10, then (19/(10 num/den))^k <= (19/10)^512 (2den/num)^L
# for all k -- false for large k.  Exhibit the first k where the two
# bounds cross for the tightest failing ladder entry 243/128 at L = 512.
num, den, L = 243, 128, 512
# locate the crossing by logs, then certify exactly by integers at k*, k*-1
from math import log
k_est = (512 * log(19 / 10) + L * log(2 * den / num)) / (log(19 / 10) - log(num / den))
k = int(k_est) - 5
def lower_gt_upper(k):
    # (19/10)^(k-512) > (2den/num)^L (num/den)^k
    # <=> 19^(k-512) * num^L * den^k * 10^512 > 10^k * (2den)^L * num^k  (k >= 512)
    return 19 ** (k - 512) * num ** L * den ** k > 10 ** (k - 512) * (2 * den) ** L * num ** k
while not lower_gt_upper(k):
    k += 1
assert not lower_gt_upper(k - 1)
print(f'E0 logic: lower (19/10)^(k-512) exceeds upper (2den/num)^512 (243/128)^k '
      f'first at k = {k} (float estimate {k_est:.0f}); so both all-k bounds cannot hold')
