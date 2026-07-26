#!/usr/bin/env python3
"""V10 original attack for L192: independent recomputation of ALL 27
table cells (incl. the 18 D-demand display cells the evidence does not
certify), the cadence/log display constants, and the relative-slack
claim. Exact integer arithmetic; log_6 enclosures by binary search on
6^m <= x^M (M = 10^5)."""
import sys
from fractions import Fraction

S = 10 ** 30
M = 10 ** 5


def iroot_floor(n, k):
    lo, hi = 0, 1
    while hi ** k <= n:
        hi *= 2
    while lo < hi - 1:
        mid = (lo + hi) // 2
        if mid ** k <= n:
            lo = mid
        else:
            hi = mid
    return lo


def pow56(p):
    f = iroot_floor(p ** 5 * S ** 6, 6)
    return Fraction(f, S), Fraction(f + 1, S)


def log6_enc(num, den):
    """[m/M, (m+1)/M] enclosure of log_6(num/den), num/den >= 1."""
    X = num ** M
    D = den ** M
    lo, hi = 0, 1
    while 6 ** hi * D <= X:
        hi *= 2
    while lo < hi - 1:
        mid = (lo + hi) // 2
        if 6 ** mid * D <= X:
            lo = mid
        else:
            hi = mid
    return Fraction(lo, M), Fraction(lo + 1, M)


TABLE = (
    (2, '9.383', '1.250', '-0.590'),
    (3, '63.92', '2.320', '0.481'),
    (4, '435.5', '3.391', '1.552'),
    (5, '2.967e3', '4.462', '2.623'),
    (6, '2.021e4', '5.533', '3.694'),
    (8, '9.383e5', '7.675', '5.836'),
    (10, '4.355e7', '9.817', '7.977'),
    (12, '2.021e9', '11.959', '10.119'),
    (15, '6.392e11', '15.171', '13.332'),
)


def main():
    ok = True
    kf = Fraction(1000, 4947)
    l6_10 = log6_enc(10, 1)
    l6_4947 = log6_enc(4947, 1000)
    l6_27 = log6_enc(27, 1)
    tolD = Fraction(1, 1000)  # display tolerance: half-unit last decimal + enc width
    for k, t_str, d1_str, d27_str in TABLE:
        p = 10 ** k
        lo56, hi56 = pow56(p)
        t_lo, t_hi = kf * lo56, kf * hi56
        t_val = Fraction(t_str.replace('e', 'E'))
        mant, _, exp = t_str.partition('e')
        decimals = len(mant.split('.')[1]) if '.' in mant else 0
        ulp = Fraction(10) ** (int(exp or 0) - decimals)
        good_t = abs(t_val - t_lo) <= ulp * Fraction(51, 100)
        # D1 = (5/6) k log6(10) - log6(4.947)
        d1_lo = Fraction(5, 6) * k * l6_10[0] - l6_4947[1]
        d1_hi = Fraction(5, 6) * k * l6_10[1] - l6_4947[0]
        good_d1 = d1_lo - tolD <= Fraction(d1_str) <= d1_hi + tolD
        d27_lo, d27_hi = d1_lo - l6_27[1], d1_hi - l6_27[0]
        good_d27 = d27_lo - tolD <= Fraction(d27_str) <= d27_hi + tolD
        row_ok = good_t and good_d1 and good_d27
        ok = ok and row_ok
        print(f'[{"ok" if row_ok else "FAIL"}] p=10^{k}: {t_str} / '
              f'{d1_str} / {d27_str}')
    checks = []
    lo, hi = pow56(10)
    checks.append(('10^(5/6) ~ 6.8129', abs(Fraction('6.8129') - lo) < Fraction(1, 10 ** 4)))
    lo6, _ = pow56(6)
    checks.append(('6^(5/6) ~ 4.4510', abs(Fraction('4.4510') - lo6) < Fraction(1, 10 ** 4)))
    dec = Fraction(5, 6) * l6_10[0]
    checks.append(('D-cadence/decade ~ 1.0709', abs(Fraction('1.0709') - dec) < Fraction(1, 1000)))
    checks.append(('log6(4.947) ~ 0.8923', abs(Fraction('0.8923') - l6_4947[0]) < Fraction(1, 1000)))
    checks.append(('log6(27) ~ 1.8394', abs(Fraction('1.8394') - l6_27[0]) < Fraction(1, 1000)))
    from math import factorial
    e_lo = sum(Fraction(1, factorial(n)) for n in range(13))
    e_hi = e_lo + Fraction(2, factorial(13))
    r_lo = Fraction(iroot_floor(e_lo.numerator * S ** 2 // e_lo.denominator, 2), S)
    r_hi = Fraction(iroot_floor(e_hi.numerator * S ** 2 // e_hi.denominator, 2) + 1, S)
    slack_lo = Fraction(4947, 1000) / (3 * r_hi) - 1
    slack_hi = Fraction(4947, 1000) / (3 * r_lo) - 1
    checks.append((f'slack 4947/1000 vs 3e^(1/2) in ({float(slack_lo):.3e},'
                   f' {float(slack_hi):.3e}) < 1.7e-4',
                   0 < slack_lo and slack_hi < Fraction(17, 100000)))
    for name, good in checks:
        ok = ok and good
        print(f'[{"ok" if good else "FAIL"}] {name}')
    print('ALL 27 CELLS + DISPLAYS INDEPENDENTLY CONFIRMED' if ok
          else 'DISCREPANCY FOUND')
    return 0 if ok else 1


if __name__ == '__main__':
    sys.exit(main())
