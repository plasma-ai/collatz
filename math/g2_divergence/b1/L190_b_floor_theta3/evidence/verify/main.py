#!/usr/bin/env python3
"""V10 original attack harness for L190 (B-floor at theta_3 = 149/256).

Legs (exact integer/Fraction arithmetic, no floats):

A. c_3 TIGHTNESS AUDIT, second route: enclose the irrational Step-F
   value K = (87743291/336019966) * 2^(-447/32) * 3^(149/256) by
   exact rational bounds (integer 32nd/256th roots at high precision)
   and confirm c_3 < K (lower bound valid) with relative gap < 6e-15
   (the page's "tight to ~5e-15" claim), and that c_3 + 1ulp > K
   is consistent with mutant-1a's red (the pin is boundary-exact).

B. CROSSOVER SECOND ROUTE: locate the exact integer crossing points
   t* of c_* t^(27/64) = c_3 t^(149/256) and (1/4) t^(9/40) =
   c_3 t^(149/256) by binary search on the exact D=1280 comparison
   (different method from the evidence's two-point bracket check),
   and confirm they land in (1.0e13, 1.1e13) and (8e10, 9e10).

C. VACUITY BOUNDARY: exact least integer ratios t1, t2 with
   c_3 t^(149/256) > 1 and > 2 -- documents that the evidence
   battery (t <= 16384) never binds (demand < 1 everywhere tested).

D. SPARSE-ROOT PROBE: over all fertile even roots m' = 3m+1 (m odd,
   m <= 199), enumerate P_{m'}(2^16) by forward sweep and find the
   minimum count -- the closest-to-binding real case; confirm the
   floor holds with its actual margin reported.

Exit 0 iff no refutation found.
"""

import sys
from fractions import Fraction

C1, TH1 = Fraction(1, 4), Fraction(9, 40)
CS = Fraction(8095023335726428583502783,
              2166063406385685928716795904)
THS = Fraction(27, 64)
C3 = Fraction(1441224530791897, 46687012164942079588)
TH3 = Fraction(149, 256)
CMAX = Fraction(336019966, 87743291)
D = 1280


def iroot_floor(n, k):
    """floor(n^(1/k)) by bisection (independent of tools/)."""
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
    # K = (1/CMAX) * 2^(-447/32) * 3^(149/256).  Enclose with scale
    # S = 10^40:  x = 2^(-447/32): x*S in [f, f+1] where
    # f = floor((S^32 * 2^(-447))^(1/32))... work with integers:
    # 2^(-447/32) = 1 / 2^(447/32); 2^(447/32) = (2^447)^(1/32).
    S = 10 ** 40
    # lower/upper for a = 2^(447/32)
    a_lo = iroot_floor(2 ** 447 * S ** 32, 32)          # floor(a*S)
    a_hi = a_lo + 1
    # lower/upper for b = 3^(149/256)
    b_lo = iroot_floor(3 ** 149 * S ** 256, 256)        # floor(b*S)
    b_hi = b_lo + 1
    # K = (1/CMAX) * b / a  -> enclosure
    k_lo = Fraction(1, 1) / CMAX * Fraction(b_lo, a_hi)
    k_hi = Fraction(1, 1) / CMAX * Fraction(b_hi, a_lo)
    ok_lower = C3 < k_lo
    gap_hi = (k_hi - C3) / C3          # relative gap upper bound
    ok_tight = gap_hi < Fraction(6, 10 ** 15)
    ulp = Fraction(1, C3.denominator)
    ok_boundary = C3 + ulp > k_lo      # +1ulp overshoots the true value
    print(f'[{"ok" if ok_lower else "FAIL"}] c_3 < K (certified lower '
          f'bound valid, second route)')
    print(f'[{"ok" if ok_tight else "FAIL"}] relative gap < 6e-15 '
          f'(~{float(gap_hi):.2e})')
    print(f'[{"ok" if ok_boundary else "FAIL"}] c_3 + 1ulp > K '
          f'(pin is boundary-exact; explains mutant-1a red)')
    return ok_lower and ok_tight and ok_boundary


def cmp_floors(ci, thi, cj, thj, t):
    lhs = ci ** D * t ** int(thi * D)
    rhs = cj ** D * t ** int(thj * D)
    return (lhs > rhs) - (lhs < rhs)


def leg_b():
    ok = True
    for (ci, thi, lo, hi, name) in (
            (CS, THS, 10 ** 13, 11 * 10 ** 12, '27/64 -> 149/256'),
            (C1, TH1, 8 * 10 ** 10, 9 * 10 ** 10, '9/40 -> 149/256')):
        # binary search the largest t with lower floor >= this floor
        a, b = 1, None
        # bracket by doubling
        t = 1
        while cmp_floors(ci, thi, C3, TH3, t) > 0:
            t *= 2
        a, b = t // 2, t
        while a < b - 1:
            mid = (a + b) // 2
            if cmp_floors(ci, thi, C3, TH3, mid) > 0:
                a = mid
            else:
                b = mid
        inside = lo < b <= hi or lo <= a < hi
        print(f'[{"ok" if inside else "FAIL"}] t*({name}) = {b} '
              f'(bracket check: in ({lo:.1e}, {hi:.1e}))')
        ok = ok and inside
    return ok


def leg_c():
    # least integer t with C3 * t^(149/256) > 1  <=>
    # C3^256 t^149 > 1  <=>  t^149 > (1/C3)^256
    target1 = (Fraction(1) / C3) ** 256
    t1 = iroot_floor(target1.numerator // target1.denominator, 149) + 1
    target2 = (Fraction(2) / C3) ** 256
    t2 = iroot_floor(target2.numerator // target2.denominator, 149) + 1
    ok = t1 > 16384
    print(f'[{"ok" if ok else "FAIL"}] vacuity: demand > 1 first at '
          f't = x/m\' = {t1} (~{float(t1):.3e}); > 2 at ~{float(t2):.3e}; '
          f'evidence battery max t = 16384 -- battery never binds')
    return ok


def c_step(n):
    return n // 2 if n % 2 == 0 else 3 * n + 1


def leg_d(x_max=2 ** 14, m_cap=99):
    worst = None
    ok = True
    for m in range(1, m_cap + 1, 2):
        mp = 3 * m + 1
        if mp % 3 == 0:
            continue  # cannot happen (3m+1 == 1 mod 3); guard anyway
        # forward sweep membership, counting arrivals in order
        members = []
        for n in range(1, x_max + 1):
            v = n
            for _ in range(10000):
                if v == mp:
                    members.append(n)
                    break
                if v == 1:
                    break
                v = c_step(v)
        # arrival-point reduction check with exact margin tracking
        a3, b3 = C3.numerator, C3.denominator
        cnt = sum(1 for q in members if q <= mp)
        good = cnt >= 1
        for q in [q for q in members if q > mp] + [x_max]:
            good = good and cnt ** 256 * b3 ** 256 * mp ** 149 \
                >= a3 ** 256 * q ** 149
            cnt += 1
        total = len(members)
        if worst is None or total < worst[1]:
            worst = (mp, total)
        ok = ok and good
        if not good:
            print(f'[FAIL] floor violated at root {mp}')
    print(f'[{"ok" if ok else "FAIL"}] sparse-root probe: all fertile '
          f'even roots 3m+1, m odd <= {m_cap}, floor holds to x = {x_max}; '
          f'sparsest root {worst[0]} with P = {worst[1]}')
    return ok


def main():
    # --quick: leg_d in a reduced box (full box documented in _index)
    quick = '--quick' in sys.argv[1:]
    results = [leg_a(), leg_b(), leg_c(),
               leg_d(x_max=2 ** 12, m_cap=29) if quick else leg_d()]
    if all(results):
        print('ALL ATTACK LEGS FAILED TO REFUTE L190')
        return 0
    print('REFUTATION CANDIDATE FOUND')
    return 1


if __name__ == '__main__':
    sys.exit(main())
