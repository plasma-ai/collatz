#!/usr/bin/env python3
"""Reviewer's independent checks for L32 (fresh-context review).

Routes differ structurally from evidence/main.py:
- heavy-word counts by a Pascal-triangle row recursion (no math.comb) and,
  for k <= 20, by brute-force enumeration of all 2^k words;
- e^(-1/200) bounded from BELOW by the alternating series
  1 - x + x^2/2 - x^3/6 (x = 1/200), so the check #heavy(k) <= 2^k * L^k
  with L < e^(-1/200) is sufficient for the proof's Fact 2 and uses no
  upper enclosure of e^(1/200);
- Fact 1 / part (ii) exponents re-derived as Fractions from the statement's
  constants rather than copied;
- 3^200 < 2^317 re-checked by bit_length (no direct power comparison);
- cosh(t) <= exp(t^2/2) termwise coefficient check for the first 60 terms;
- N1 / N2 thresholds located from the inequality itself, for several C1.
Exact arithmetic only.  Exit 0 iff all checks pass.
"""
import sys
from fractions import Fraction as F
from itertools import product
from math import factorial

fails = []
def check(name, ok):
    print(f'  [{"ok" if ok else "FAIL"}] {name}')
    if not ok:
        fails.append(name)

# ---- Fact 0a by bit lengths: 3^200 has bit_length b iff 2^(b-1) <= 3^200 < 2^b
p = 3 ** 200
check('3^200 < 2^317 via bit_length (bit_length == 317)', p.bit_length() == 317 and p < (1 << 317))
check('3^200 > 2^316 (so the certificate is tight to one bit)', p > (1 << 316))

# ---- Fact 1 exponents from the statement's constants
gamma = F(11, 20)
log2_3_upper = F(317, 200)
log2_lambda_upper = gamma * log2_3_upper - 1
check('gamma*log2(3)_upper - 1 = -513/4000', log2_lambda_upper == F(-513, 4000))
check('-513/4000 < -1/8', log2_lambda_upper < F(-1, 8))

# ---- Fact 2: cosh t <= exp(t^2/2) termwise: 1/(2m)! <= 1/(2^m m!)
check('(2m)! >= 2^m m! for m <= 60', all(factorial(2 * m) >= 2 ** m * factorial(m) for m in range(61)))
# Chernoff exponent at t = 1/10
t = F(1, 10)
check('t^2/2 - t/10 = -1/200 at t = 1/10', t * t / 2 - t / 10 == F(-1, 200))

# ---- Fact 2 count bound, independent route
x = F(1, 200)
L = 1 - x + x ** 2 / 2 - x ** 3 / 6          # alternating series: L <= e^(-x)
check('alternating-series lower bound L for e^(-1/200) is < 1 and > 199/200', F(199, 200) < L < 1)
row = [1]  # Pascal row for k = 0
K_MAX = 1200
worst_ratio = F(0)
ok_all = True
first_fail = None
for k in range(1, K_MAX + 1):
    row = [1] + [row[i] + row[i + 1] for i in range(len(row) - 1)] + [1]
    thr = -((-11 * k) // 20)                 # ceil(11k/20)
    heavy = sum(row[thr:])
    # heavy <= 2^k L^k  <=>  heavy * L.denominator^k <= 2^k * L.numerator^k
    lhs = heavy * L.denominator ** k
    rhs = (2 ** k) * L.numerator ** k
    if lhs > rhs:
        ok_all = False
        first_fail = first_fail or k
    # record how much of the cap is used (ratio heavy / (2^k L^k))
    r = F(lhs, rhs)
    if r > worst_ratio:
        worst_ratio = r
check(f'#heavy(k) <= 2^k * L^k (hence <= 2^k e^(-k/200)) for 1 <= k <= {K_MAX}, Pascal route', ok_all)
print(f'      max used fraction of cap over k <= {K_MAX}: {float(worst_ratio):.6f}; first failure k = {first_fail}')

# brute force for k <= 20
def heavy_brute(k):
    return sum(1 for w in product((0, 1), repeat=k) if 20 * sum(w) >= 11 * k)
row = [1]
brute_ok = True
for k in range(1, 21):
    row = [1] + [row[i] + row[i + 1] for i in range(len(row) - 1)] + [1]
    thr = -((-11 * k) // 20)
    if heavy_brute(k) != sum(row[thr:]):
        brute_ok = False
check('brute-force heavy enumeration agrees with Pascal route for k <= 20', brute_ok)

# ---- Part (i) sanity: R_k finite and >= 1 requires lambda < 1 -- follows from Fact 1.
# ---- Part (ii) exponent bookkeeping from the statement's constants
theta = F(97, 100)
depth_frac = F(7, 20)
first_term_exp = depth_frac / 8            # 2^(-k*/8) <= N^(-7/160)
gap = first_term_exp - (1 - theta)
check('first-term exponent gap 7/160 - 3/100 = 11/800 > 0', gap == F(11, 800) and gap > 0)
# N1: N^(11/800) > 2 <=> N > 2^(800/11); 800/11 = 72.72..., so 2^73 works and 2^72 does not
check('N1: 73 * 11 > 800 and 72 * 11 <= 800 (threshold located)', 73 * 11 > 800 and 72 * 11 <= 800)
log2_32_upper = log2_3_upper - 1            # log2(3/2) < 117/200
check('log2(3/2) upper 117/200', log2_32_upper == F(117, 200))
second_exp = depth_frac * log2_32_upper     # 819/4000
check('(7/20)(117/200) = 819/4000', second_exp == F(819, 4000))
shell_exp = theta / 2                       # s^theta > N^(theta/2)
check('theta/2 = 1940/4000', shell_exp == F(1940, 4000))
slack = shell_exp - second_exp
check('slack 1940/4000 - 819/4000 = 1121/4000', slack == F(1121, 4000))
# monotonicity threshold: ln(2N) > 4000/1121 needed; 4000/1121 < 4 < ln 64
check('4000/1121 < 4', F(4000, 1121) < 4)
# N2(C1) for N = 2^j: 4 C1 (j+1) <= 2^(1121 j / 4000)  <=>  (4 C1 (j+1))^4000 <= 2^(1121 j)
def n2_j(C1):
    j = 1
    while (4 * C1 * (j + 1)) ** 4000 > 2 ** (1121 * j):
        j += 1
    return j
for C1 in (1, 2, 10, 100):
    j = n2_j(C1)
    check(f'N2(C1={C1}) = 2^{j} (fails at j-1={j-1})', (4 * C1 * j) ** 4000 > 2 ** (1121 * (j - 1)))
check('N2(C1=1) located at j = 24 as the proof/evidence states', n2_j(1) == 24)
# exponent bookkeeping in the final display
exps = [F(1, 2), F(1, 4), 1 - F(7, 4000), depth_frac + F(1, 2)]
check('all four final exponents < 1; largest = 3993/4000', all(e < 1 for e in exps) and max(exps) == F(3993, 4000))
# depth restriction: ceil(0.35 log2 N) <= 0.5 log2 N for N >= 128 (check N = 2^j exactly, j >= 7,
# and worst non-power-of-two case via 0.35 L + 1 <= 0.5 L iff L >= 20/3)
check('0.15 * 7 >= 1 (k* <= (1/2) log2 N from N = 2^7)', F(15, 100) * 7 >= 1)

sys.exit(0 if not fails else 1)
