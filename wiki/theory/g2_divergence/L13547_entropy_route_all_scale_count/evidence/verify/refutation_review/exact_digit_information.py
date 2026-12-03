"""Exact digit informations J_1..J_n of the stationary offset law (Sections 2 and 5).

Independent route.  The author's kernel truncates gaps at 64 and works in
48-bit fixed point with a propagated error bound.  Here the stationary
densities rho_n on Z/3^n are computed EXACTLY: the infinite gap sum is summed
in closed form over one period T = 2*3^(n-1) of 2 mod 3^n, so rho_n has the
common denominator D_n = prod_k (2^(T_k) - 1) and integer numerators.
J_n is then enclosed rigorously by integer floor/ceil at 2^-PREC.

  rho_n(y) = 3 * sum_{g>=1} 2^-g rho_{n-1}((2^g y - 1)/3 mod 3^(n-1))   [g of the admissible parity]
  J_n      = 3^-n sum_y rho_n(y)^2 / rho_{n-1}(y mod 3^(n-1)) - 1

Usage: python exact_digit_information.py [max_level]
"""

import sys
from fractions import Fraction

PREC = 256
MAX_LEVEL = int(sys.argv[1]) if len(sys.argv) > 1 else 8
# p_h of the table in Section 5 (J_h < 2/p_h claimed for 3 <= h <= 17).
TABLE = {3: 9, 4: 12, 5: 16, 6: 20, 7: 24, 8: 29, 9: 34, 10: 40,
         11: 46, 12: 53, 13: 61, 14: 69, 15: 79, 16: 89, 17: 100}

numerators = [1]          # rho_0 = 1 on the trivial group
denominator = 1
results = {}
for n in range(1, MAX_LEVEL + 1):
    modulus = 3 ** n
    coarse = 3 ** (n - 1)
    period = 2 * coarse   # order of 2 modulo 3^n
    new = [0] * modulus
    for y in range(modulus):
        if y % 3 == 0:
            continue
        accumulator = 0
        power = 1         # 2^g mod 3^n
        for g in range(1, period + 1):
            power = power * 2 % modulus
            accumulator <<= 1
            value = power * y - 1
            if value % 3 == 0:
                accumulator += numerators[(value // 3) % coarse]
        # sum_{g>=1} 2^-g f(g) over a period: 2^T/(2^T-1) * sum_{g=1}^T 2^-g f(g)
        new[y] = 3 * accumulator
    numerators = new
    denominator *= (1 << period) - 1
    # sanity: the mean of rho_n is one
    assert sum(numerators) == modulus * denominator, n
    # J_n = 3^-n sum_y (N_n(y)/D_n)^2 / (N_{n-1}(p)/D_{n-1}) - 1
    if n == 1:
        prev_n, prev_d = [1], 1
    else:
        prev_n, prev_d = results['prev']
    lower = upper = 0
    scale = 1 << PREC
    for y in range(modulus):
        if numerators[y] == 0:
            continue
        parent = prev_n[y % coarse]
        assert parent > 0
        top = numerators[y] ** 2 * prev_d * scale
        bottom = denominator ** 2 * parent
        q, rem = divmod(top, bottom)
        lower += q
        upper += q + (rem > 0)
    # J_n in [lower/(scale*3^n) - 1, upper/(scale*3^n) - 1]
    j_lo = Fraction(lower, scale * modulus) - 1
    j_hi = Fraction(upper, scale * modulus) - 1
    results['prev'] = (numerators, denominator)
    results[n] = (j_lo, j_hi)
    line = f'level={n} J in [{float(j_lo):.15f}, {float(j_hi):.15f}]'
    if n in TABLE:
        p = TABLE[n]
        ok = p * j_hi < 2
        line += f'  table p={p}: p*J_upper={float(p * j_hi):.6f} < 2 ? {ok}'
        assert ok, n
    print(line)

# Analytic values claimed on the page.
assert results[1][0] <= Fraction(2, 3) <= results[1][1]
assert results[2][0] <= Fraction(2, 7) <= results[2][1]
print('J_1 = 2/3 and J_2 = 2/7 confirmed by enclosure width',
      float(results[2][1] - results[2][0]))
