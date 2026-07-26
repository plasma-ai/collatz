#!/usr/bin/env python3
"""V10 original attack harness for L191 (B-floor at theta_4 = 41/64).
Legs: (A) c_4 tightness audit via independent enclosure of
K4 = (78874533/403527065) 2^(-615/16) 3^(41/64); (B) exact crossover
points second route (149/256 -> 41/64 near 1e127; 9/40 -> 41/64 near
2-3e27); (C) vacuity boundary for the c_4 floor. Exact integers."""
import sys
from fractions import Fraction

C1, TH1 = Fraction(1, 4), Fraction(9, 40)
C3 = Fraction(1441224530791897, 46687012164942079588)
TH3 = Fraction(149, 256)
C4 = Fraction(236623599, 222935164968095780060)
TH4 = Fraction(41, 64)
CMAX4 = Fraction(403527065, 78874533)
D = 1280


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


def leg_a():
    S = 10 ** 40
    a_lo = iroot_floor(2 ** 615 * S ** 16, 16)     # floor(2^(615/16) S)
    b_lo = iroot_floor(3 ** 41 * S ** 64, 64)      # floor(3^(41/64) S)
    k_lo = (Fraction(1) / CMAX4) * Fraction(b_lo, a_lo + 1)
    k_hi = (Fraction(1) / CMAX4) * Fraction(b_lo + 1, a_lo)
    ok_lower = C4 < k_lo
    gap = (k_hi - C4) / C4
    ok_boundary = C4 + Fraction(1, C4.denominator) > k_lo
    print(f'[{"ok" if ok_lower else "FAIL"}] c_4 < K4 second route; '
          f'rel gap ~{float(gap):.2e}; boundary-exact: {ok_boundary}')
    return ok_lower and ok_boundary


def cmp_floors(ci, thi, cj, thj, t):
    lhs = ci ** D * t ** int(thi * D)
    rhs = cj ** D * t ** int(thj * D)
    return (lhs > rhs) - (lhs < rhs)


def leg_b():
    ok = True
    for (ci, thi, lo, hi, name) in (
            (C3, TH3, 10 ** 127, 10 ** 128, '149/256 -> 41/64'),
            (C1, TH1, 2 * 10 ** 27, 3 * 10 ** 27, '9/40 -> 41/64')):
        t = 1 << 80
        while cmp_floors(ci, thi, C4, TH4, t) > 0:
            t *= 4
        a, b = 1, t
        while a < b - 1:
            mid = (a + b) // 2
            if cmp_floors(ci, thi, C4, TH4, mid) > 0:
                a = mid
            else:
                b = mid
        inside = lo < b < hi
        print(f'[{"ok" if inside else "FAIL"}] t*({name}) = {b:.6e} '
              f'in ({lo:.0e}, {hi:.0e})')
        ok = ok and inside
    return ok


def leg_c():
    target1 = (Fraction(1) / C4) ** 64
    t1 = iroot_floor(target1.numerator // target1.denominator, 41) + 1
    ok = t1 > 16384
    print(f'[{"ok" if ok else "FAIL"}] vacuity: c_4 demand > 1 first at '
          f't = {float(t1):.3e}; battery max t = 16384 -- never binds')
    return ok


def leg_b_quick():
    # bracket endpoints only: the dominance comparison must flip sign
    # across each claimed bracket (the full bisection runs without
    # --quick and pins t* exactly)
    ok = True
    for (ci, thi, lo, hi, name) in (
            (C3, TH3, 10 ** 127, 10 ** 128, '149/256 -> 41/64'),
            (C1, TH1, 2 * 10 ** 27, 3 * 10 ** 27, '9/40 -> 41/64')):
        flip = (cmp_floors(ci, thi, C4, TH4, lo) > 0
                and cmp_floors(ci, thi, C4, TH4, hi) <= 0)
        print(f'[{"ok" if flip else "FAIL"}] t*({name}) bracketed by '
              f'({lo:.0e}, {hi:.0e}) (sign flip at endpoints)')
        ok = ok and flip
    return ok


def main():
    quick = '--quick' in sys.argv[1:]
    r = [leg_a(), leg_b_quick() if quick else leg_b(), leg_c()]
    print('ALL ATTACK LEGS FAILED TO REFUTE L191' if all(r)
          else 'REFUTATION CANDIDATE FOUND')
    return 0 if all(r) else 1


if __name__ == '__main__':
    sys.exit(main())
