#!/usr/bin/env python3
"""Reviewer's independent-route leg for L31 (fresh-context review).

Routes differ structurally from the author's evidence/main.py:
- orbit algebra (i) is checked with rho computed from the CLOSED FORM at
  every step (author: recursion at every step, closed form once at end);
- starters are a seeded pseudo-random 64-bit family plus every n < 2^12
  run for a fixed number of steps WITHOUT stopping at 1 (author: stops
  at 1, so the arrival step is never checked);
- the no-11 ceiling is checked on the itinerary STRING (regex '11') and
  a(k) <= ceil(k/2) via integer ceil (author: 2a <= k+1 counter);
- the floor chain is checked ALSO at and beyond the arrival at 1, where
  it is tight, and the sharp constant is probed (7^a fails, 8^a holds);
- the 3n-1 positive cycles are ENUMERATED below a bound (author: two
  hard-coded cycles), which also counts them;
- 2^60 > 6^23 is reduced to 2^37 > 3^23 (author: direct big ints);
- the recoding is checked through the substitution psi (0->0, 1->10)
  applied to the T-itinerary string (author: parallel orbit stepping);
- the interpolation gap is computed exactly and its true sharp bound
  (K - a)/(K(K+1)) < 1/(K+1) is compared with the proof's 2/k;
- mu_M stationarity (2/3, 1/3) is recomputed with Fractions;
- 2^{-72} arithmetic is checked as an exact rational inequality chain;
- 0-run/valuation and the (v)(b) link 'unbounded 0-runs iff sup v_2 = inf'
  are checked on finite windows via max-run == max-v_2 bookkeeping.
Exact integer/Fraction arithmetic only. Exit 0 iff all pass.
"""
import math
import random
import re
import sys
from fractions import Fraction

FAILS = []


def check(name, ok):
    print(('  [ok] ' if ok else '  [FAIL] ') + name)
    if not ok:
        FAILS.append(name)


def C(n):
    return n // 2 if n % 2 == 0 else 3 * n + 1


def T(n):
    return n // 2 if n % 2 == 0 else (3 * n + 1) // 2


def v2(n):
    return (n & -n).bit_length() - 1


def orbit(n0, steps):
    xs = [n0]
    for _ in range(steps):
        xs.append(C(xs[-1]))
    return xs


def closed_rho(par, k):
    """rho_k from the closed form, par = itinerary bits."""
    a_k = sum(par[:k])
    tot = 0
    a_j = 0
    e_j = 0
    for j in range(k):
        if par[j] == 1:
            tot += 3 ** (a_k - a_j - 1) * 2 ** e_j
            a_j += 1
        else:
            e_j += 1
    return tot


def leg_algebra_and_chains(starters, steps):
    ok = True
    for n0 in starters:
        xs = orbit(n0, steps)
        par = [x & 1 for x in xs]
        s = ''.join(map(str, par))
        ok = ok and ('11' not in s)
        for k in range(steps + 1):
            a = sum(par[:k])
            e = k - a
            n = xs[k]
            rho = closed_rho(par, k)
            ok = ok and (2 ** e * n == 3 ** a * n0 + rho)
            ok = ok and rho >= 0 and ((rho > 0) == (a > 0))
            ok = ok and n * 2 ** e >= 3 ** a * n0
            if k >= 1:
                ok = ok and a <= math.ceil(Fraction(k, 2))
            ok = ok and n0 * 8 ** a >= 2 ** k          # floor chain (iii)(b)
            ok = ok and n * n <= n0 * n0 * 2 ** (k + 3)  # envelope (iii)(c)
            # log accounting (ii) in exact multiplicative form:
            # n_k / n_0 = 3^a / 2^e * prod (1 + 1/(3 n_j)) over odd j < k
            prod = Fraction(1)
            for j in range(k):
                if par[j]:
                    prod *= 1 + Fraction(1, 3 * xs[j])
            ok = ok and Fraction(n, n0) == Fraction(3 ** a, 2 ** e) * prod
            ok = ok and prod <= Fraction(4, 3) ** a
            if not ok:
                return False, (n0, k)
    return ok, None


def leg_floor_sharpness():
    """Floor chain at and past arrival at 1; 8 is sharp, 7 fails at n0=1, k=3."""
    ok = True
    # n0 = 2^m: a(m) = 0 and n_m = 1, so n0 8^a == 2^k exactly at k = m
    for m in range(1, 40):
        xs = orbit(2 ** m, m)
        a = sum(x & 1 for x in xs[:m])
        ok = ok and a == 0 and xs[m] == 1 and (2 ** m) * 8 ** a == 2 ** m
    # n0 = 1: after one lap k = 3, a = 1: 8 >= 8 holds with equality; 7 < 8
    xs = orbit(1, 3)
    a = sum(x & 1 for x in xs[:3])
    ok = ok and xs[3] == 1 and a == 1 and 1 * 8 ** a == 2 ** 3 and 1 * 7 ** a < 2 ** 3
    # every orbit continued 3 laps beyond arrival keeps n0 8^a >= 2^k
    for n0 in range(1, 3000):
        xs = [n0]
        while xs[-1] != 1:
            xs.append(C(xs[-1]))
        for _ in range(9):
            xs.append(C(xs[-1]))
        par = [x & 1 for x in xs]
        for k in range(len(xs)):
            a = sum(par[:k])
            ok = ok and n0 * 8 ** a >= 2 ** k
    return ok


def leg_3nm1_cycles(bound):
    """Enumerate positive 3n-1 cycles with minimum element <= bound."""
    def M(x):
        return x // 2 if x % 2 == 0 else 3 * x - 1
    found = {}
    for n0 in range(1, bound + 1):
        x = n0
        seen = set()
        cap = 0
        while x not in seen and x <= 10 ** 9 and cap < 10 ** 4:
            seen.add(x)
            x = M(x)
            cap += 1
        if x in seen:
            # close the cycle from x
            cyc = [x]
            y = M(x)
            while y != x:
                cyc.append(y)
                y = M(y)
            found[min(cyc)] = cyc
    report = {}
    ok = True
    for mn, cyc in sorted(found.items()):
        p = len(cyc)
        a = sum(1 for y in cyc if y % 2 == 1)
        e = p - a
        # rho_p under 3n-1 from the (i)-analog recursion (deposit -2^e)
        n0 = cyc[0]
        rho, ee, pow2e = 0, 0, 1
        x = n0
        for _ in range(p):
            if x % 2 == 1:
                rho = 3 * rho - pow2e
            else:
                ee += 1
                pow2e *= 2
            x = M(x)
        ok = ok and x == n0 and n0 * (2 ** e - 3 ** a) == rho and rho < 0
        ok = ok and 3 ** a > 2 ** e and 6 ** a > 2 ** p
        # delta > log2/log6 exactly: a log 6 > p log 2 iff 6^a > 2^p
        report[mn] = (p, a, sorted(y for y in cyc if y % 2 == 1))
    return ok, report


def leg_recoding(starters, m_steps):
    ok = True
    worst_ratio = Fraction(0)  # max of |gap| * k, compare with 2 and 1
    for n0 in starters:
        # T itinerary
        t = []
        x = n0
        for _ in range(m_steps):
            t.append(x & 1)
            x = T(x)
        t_str = ''.join(map(str, t))
        psi = t_str.replace('1', 'X').replace('0', '0').replace('X', '10')
        # C itinerary of the same length
        K = len(psi)
        xs = orbit(n0, K)
        c_str = ''.join(str(y & 1) for y in xs[:K])
        ok = ok and psi == c_str
        # k(m) = m + b(m), a(k(m)) = b(m), C^{k(m)} = T^m
        b = 0
        y = n0
        for m in range(1, m_steps + 1):
            b += t[m - 1]
            y = T(y)
            km = m + b
            a_km = sum(xs[j] & 1 for j in range(km))
            ok = ok and a_km == b and xs[km] == y
            ok = ok and Fraction(a_km, km) == Fraction(b, m) / (1 + Fraction(b, m))
            if t[m - 1] == 1 and m >= 2:
                # intermediate C-time k = k(m-1) + 1 lies strictly inside
                kprev = km - 2
                if kprev >= 1:
                    a_prev = sum(xs[j] & 1 for j in range(kprev))
                    kk = kprev + 1
                    gap = abs(Fraction(a_prev + 1, kk) - Fraction(a_prev, kprev))
                    ok = ok and gap == Fraction(kprev - a_prev, kprev * kk)
                    ok = ok and gap <= Fraction(1, kk) <= Fraction(2, kk)
                    worst_ratio = max(worst_ratio, gap * kk)
    return ok, worst_ratio


def leg_zero_runs(starters, steps):
    ok = True
    for n0 in starters:
        xs = orbit(n0, steps)
        par = ''.join(str(x & 1) for x in xs)
        for k, x in enumerate(xs):
            run = len(par[k:]) - len(par[k:].lstrip('0'))
            v = v2(x)
            if k + v < len(par):
                ok = ok and run == v
            else:
                ok = ok and run >= len(par) - k
        # (v)(b) finite link: max 0-run in window == max v_2 over window
        # (restricting to runs that end inside the window)
        runs = [len(r) for r in re.findall('0+1', par)]
        vs = [v2(x) for k, x in enumerate(xs) if k + v2(x) < len(xs)]
        if runs and vs:
            ok = ok and max(runs) - 1 == max(vs)
    return ok


def leg_constants():
    ok = 2 ** 60 > 6 ** 23
    ok = ok and 2 ** 37 > 3 ** 23  # divide both sides by 2^23
    ok = ok and str(6 ** 23) == '789730223053602816'
    ok = ok and str(2 ** 60) == '1152921504606846976'
    ok = ok and Fraction(23, 60) - Fraction(1, 3) == Fraction(1, 20)
    ok = ok and 6 < 8 and 8 < 10 and 24 > 20 and Fraction(20, 3) > 6
    # constant collapse 3 * 2 * (4/3) = 8 and 3 * 2 * (10/9) = 20/3
    ok = ok and Fraction(3) * 2 * Fraction(4, 3) == 8
    ok = ok and Fraction(3) * 2 * Fraction(10, 9) == Fraction(20, 3)
    # T/C threshold correspondence x -> x/(1+x): (log2/log3)/(1+log2/log3)
    # = log2/(log3+log2) is an identity of the form u/(1+u) with u=L2/L3
    # check with exact symbolic surrogate: u = p/q -> (p/q)/(1+p/q) = p/(p+q)
    for p, q in ((2, 3), (7, 11), (1, 1)):
        u = Fraction(p, q)
        ok = ok and u / (1 + u) == Fraction(p, p + q)
    # 2^{-72} chain: (1/2)(1/3) 2^{-71} < 2^{-72} iff 1/6 < 1/2 (log 6 > 1 used)
    ok = ok and Fraction(1, 2) * Fraction(1, 3) * Fraction(1, 2 ** 71) < Fraction(1, 2 ** 72)
    # mu_M stationarity with (2/3, 1/3), P(0->0)=P(0->1)=1/2, P(1->0)=1
    pi0, pi1 = Fraction(2, 3), Fraction(1, 3)
    ok = ok and pi0 == pi0 * Fraction(1, 2) + pi1 * 1 and pi1 == pi0 * Fraction(1, 2)
    # e < 3 < 6 hence ln 6 > 1: certify e < 3 by partial sums + tail bound
    s = sum(Fraction(1, math.factorial(i)) for i in range(0, 8))
    tail = Fraction(1, math.factorial(8)) * 2  # crude geometric tail bound
    ok = ok and s + tail < 3
    # 5n+1 no-11 and algebra 2^e n = 5^a n0 + rho on a finite window
    for n0 in (7, 13, 17, 27):
        x, a, e, rho, pow2e = n0, 0, 0, 0, 1
        prev_odd = False
        for _ in range(200):
            odd = x % 2 == 1
            ok = ok and not (odd and prev_odd)
            ok = ok and pow2e * x == 5 ** a * n0 + rho
            if odd:
                rho = 3 * 0 + 5 * rho + pow2e
                a += 1
                x = 5 * x + 1
            else:
                e += 1
                pow2e *= 2
                x //= 2
            prev_odd = odd
    return ok


def leg_ceiling_witness():
    n = 2 ** 30 - 1
    xs = orbit(n, 61)
    s = ''.join(str(x & 1) for x in xs[:61])
    ok = s == '10' * 30 + '0'
    for k in range(1, 61):
        a = s[:k].count('1')
        ok = ok and a <= (k + 1) // 2
        if k % 2 == 1:
            ok = ok and a == (k + 1) // 2
    return ok


def leg_tail_third():
    """Orbits reaching 1: 3 a(k) - k stays within a bounded band."""
    ok = True
    for n0 in list(range(1, 400)) + [27, 703, 837799]:
        xs = [n0]
        while xs[-1] != 1:
            xs.append(C(xs[-1]))
        k0 = len(xs) - 1
        a0 = sum(x & 1 for x in xs[:k0])
        for extra in range(1, 200):
            xs.append(C(xs[-1]))
            k = k0 + extra
            a = sum(x & 1 for x in xs[:k])
            # exact: 3a - k = 3a0 - k0 + (3 * laps_odd - extra) in {-2..2} band
            ok = ok and abs((3 * a - k) - (3 * a0 - k0)) <= 2
    return ok


def main():
    rng = random.Random(20260918)
    rand64 = [rng.getrandbits(64) | 1 for _ in range(40)]
    small = list(range(1, 2 ** 12))
    ok, where = leg_algebra_and_chains(small, 60)
    check('(i),(ii) exact multiplicative form,(iii)(a) no-11 + ceil, (iii)(b) chain, envelope: '
          'all n0 < 2^12 x 60 steps, NOT stopping at 1, rho by closed form each step'
          + ('' if ok else f' first failure {where}'), ok)
    ok, where = leg_algebra_and_chains(rand64, 300)
    check('same on 40 seeded 64-bit odd starters x 300 steps'
          + ('' if ok else f' first failure {where}'), ok)
    check('floor chain sharp: equality at n0=2^m (k=m) and at n0=1 (k=3) where 7^a fails; '
          'holds 3 laps beyond arrival for n0 < 3000', leg_floor_sharpness())
    ok, rep = leg_3nm1_cycles(200000)
    check(f'3n-1 positive cycles enumerated (min <= 2e5): {rep}; each has '
          'n0(2^e-3^a) = rho_p < 0, 3^a > 2^e, 6^a > 2^p', ok)
    check('exactly THREE positive 3n-1 cycles found (through 1, 5, 17)',
          sorted(rep) == [1, 5, 17])
    ok, worst = leg_recoding(list(range(1, 600)) + rand64[:10], 80)
    check(f'(iii)(e) via substitution psi on T-itinerary; k(m)=m+b(m), a(k(m))=b(m), '
          f'alpha=beta/(1+beta); gap = (K-a)/(K(K+1)) exactly; max gap*k = {worst} '
          f'(= 1 attained when a(K)=0: sharp bound is 1/k; the proof\'s 2/k is valid, not sharp)', ok and worst <= 1)
    check('(v)(a) 0-run at k == v_2(n_k); finite (v)(b) link max-run == max-v_2',
          leg_zero_runs(list(range(1, 1500)) + rand64[:10], 300))
    check('constants: 2^37 > 3^23 route, 6^23 digits, 1/20 room, collapses 8 and 20/3, '
          'x/(1+x) threshold identity, 2^-72 chain, mu_M stationarity, e < 3, '
          '5n+1 algebra 2^e n = 5^a n0 + rho with no-11', leg_constants())
    check('ceiling witness 2^30 - 1 has itinerary (10)^30 0', leg_ceiling_witness())
    check('orbits reaching 1: 3a(k) - k stays in a band of width 2 around its arrival value',
          leg_tail_third())
    print('ALL PASS' if not FAILS else f'FAILURES: {FAILS}')
    return 0 if not FAILS else 1


if __name__ == '__main__':
    sys.exit(main())
