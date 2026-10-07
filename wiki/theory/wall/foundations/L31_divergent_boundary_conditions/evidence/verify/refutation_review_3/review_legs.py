#!/usr/bin/env python3
"""Independent review legs for the L31 refutation-charge review.

Run from the repository root:

    python3 wiki/theory/wall/foundations/L31_divergent_boundary_conditions/evidence/verify/refutation_review_3/review_legs.py

The program needs only the Python standard library; it does not import
the shared ``tools`` package or the evidence program, and implements
its own maps. It is deterministic, uses exact integer and Fraction
arithmetic for every pass/fail decision (the one Decimal cross-check in
leg 6 is reported, never decides), and exits 0 iff every leg passes.
Runtime is a few seconds.

Legs (each names the input that would make it fail):

1. Closed form of rho at EVERY step (not via the recursion), the lower
   bound of (i), and the exact equality sets of the de-logarithmed
   floor chain n_0 8^a(k) >= 2^k (equality iff n_0 = 2^m and
   k = m + 3j) and of the envelope n_k^2 <= n_0^2 2^(k+3) (equality iff
   n_0 = 1, k = 1), computed from actual orbits. Fails if any equality
   point outside the predicted set appears or a predicted one is absent.
2. Symbolic route for (iii)(a), (iii)(e), (v)(a): the C-itinerary prefix
   pi(n_0) is compared with psi(Q(n_0)) built from T-steps by the block
   substitution 0 -> 0, 1 -> 10; no factor 11; a(k) <= ceil(k/2);
   alpha at C-times k(m) = m + b(m) equals beta/(1+beta); 0-runs read
   off psi(Q) have length v_2(n_k).
3. Exact (ii) identity de-logarithmed: 2^e(k) n_k = n_0 3^a(k)
   prod_{odd j<k} (1 + 1/(3 n_j)), and E_k <= a log(4/3) as
   prod <= (4/3)^a, and E_k <= sum 1/(3 n_j) via prod <= exp(S),
   checked at orbit end in the stronger exact form prod <=
   sum_{i<=a} S^i/i! (S = sum 1/(3 n_j)). Fails on a wrong error term.
4. Trivial-cycle tightness of (iii)(b): for n_0 in {1, 2, 4} every odd
   value is 1 (each error term is exactly log(4/3)) and n_0 8^a = 2^k
   on one residue class of k mod 3; 3 a(k) - k stays bounded.
5. Cycle accounting and cousins: every cycle of C, of the 3n-1 map and
   of the 5n+1 map entered from a start <= B (orbits capped) is found
   by cycle detection; for C every cycle satisfies 2^e > 3^a and
   p <= 3a (density in [1/3, log2/log6)), with p = 3a only on (1,4,2);
   for 3n-1 every cycle satisfies 3^a > 2^e (density > log2/log6) and
   the cycle set is exactly {1,2}, the 5-cycle and the 17-cycle with
   the stated periods and odd values; for 5n+1 every cycle satisfies
   2^e > 5^a (density < log2/log10, the 5n+1 analog of (iii)(d)).
6. Constants: 2^60 and 6^23 digit strings by repeated multiplication;
   23/60 - 1/3 = 1/20; 6 < 8; 24 > 20; 4 < 6 (log2/log6 < 1/2);
   e < 6 by an exact rational bound on the exponential series; the
   conditional (iii)(d) chain (1/2)(1/3)2^-71 < 2^-72; the nontrivial
   floor constant 3 * 2 * (10/9) = 20/3. A Decimal cross-check of
   log2/log6 is reported only.
7. Empirical measures (iv): for orbit prefixes, cylinder frequencies of
   every word w of length <= 4 satisfy |f_k(w) - f_k(0w) - f_k(1w)| <=
   2/k (invariance defect), f_k(11) = 0, and f_k([1]) = alpha_k.
"""

import sys
from decimal import Decimal, getcontext
from fractions import Fraction
from itertools import product


def c_map(n):
    return n // 2 if n % 2 == 0 else 3 * n + 1


def t_map(n):
    return n // 2 if n % 2 == 0 else (3 * n + 1) // 2


def m31(n):
    return n // 2 if n % 2 == 0 else 3 * n - 1


def m51(n):
    return n // 2 if n % 2 == 0 else 5 * n + 1


def v2(n):
    return (n & -n).bit_length() - 1


RESULTS = []


def record(name, ok):
    RESULTS.append((name, ok))
    print(f'  [{"ok" if ok else "FAIL"}] {name}')


# ------------------------------------------------------------ leg 1

def leg1(bound=600, tail=12):
    ok = True
    floor_eq = set()
    env_eq = set()
    for n0 in range(1, bound + 1):
        # orbit until 1 plus a tail of `tail` further steps
        vals = [n0]
        n, hit = n0, None
        while True:
            if n == 1 and hit is None:
                hit = len(vals) - 1
            if hit is not None and len(vals) - 1 >= hit + tail:
                break
            if len(vals) > 10 ** 4:
                raise RuntimeError(f'orbit of {n0} exceeds the step cap')
            n = c_map(n)
            vals.append(n)
        odd_pos = []  # (a(j), e(j)) at odd steps j
        a = e = 0
        for k, nk in enumerate(vals):
            rho = sum(3 ** (a - aj - 1) * 2 ** ej for aj, ej in odd_pos)
            ok = ok and 2 ** e * nk == 3 ** a * n0 + rho
            ok = ok and (rho > 0) == (a > 0)
            ok = ok and 2 ** e * nk >= 3 ** a * n0
            if n0 * 8 ** a == 2 ** k:
                floor_eq.add((n0, k))
            ok = ok and n0 * 8 ** a >= 2 ** k
            if nk * nk == n0 * n0 * 2 ** (k + 3):
                env_eq.add((n0, k))
            ok = ok and nk * nk <= n0 * n0 * 2 ** (k + 3)
            if nk % 2 == 1:
                odd_pos.append((a, e))
                a += 1
            else:
                e += 1
    # predicted floor equality set inside the computed windows
    predicted = set()
    for m in range(0, bound.bit_length() + 1):
        n0 = 2 ** m
        if n0 > bound:
            break
        for k in range(m, m + tail + 1):
            if (k - m) % 3 == 0:
                predicted.add((n0, k))
    ok_floor = floor_eq == predicted
    ok_env = env_eq == {(1, 1)}
    record(f'leg 1: closed-form rho at every step and (i) bound, n0 <= '
           f'{bound} to 1 plus {tail} steps', ok)
    record('leg 1: floor-chain equality set is exactly {(2^m, m + 3j)} '
           f'({len(floor_eq)} points)', ok_floor)
    record('leg 1: envelope equality set is exactly {(1, 1)}', ok_env)


# ------------------------------------------------------------ leg 2

def leg2(bound=1500, t_steps=80):
    ok = True
    for n0 in list(range(1, bound + 1)) + [2 ** 89 - 1, 3 ** 60 + 2,
                                            837799, 2 ** 64 + 7]:
        # Q prefix by T-steps, then psi
        q, tn = [], n0
        for _ in range(t_steps):
            q.append(tn % 2)
            tn = t_map(tn)
        word = []
        kms = [0]
        b = 0
        for m, bit in enumerate(q, start=1):
            word.extend([1, 0] if bit else [0])
            b += bit
            kms.append(m + b)
        # pi prefix by C-steps, with values
        vals, cn = [], n0
        for _ in range(len(word)):
            vals.append(cn)
            cn = c_map(cn)
        pi = [x % 2 for x in vals]
        ok = ok and pi == word
        ok = ok and all(not (pi[i] and pi[i + 1]) for i in range(len(pi) - 1))
        acount = 0
        for k in range(1, len(pi) + 1):
            acount += pi[k - 1]
            ok = ok and acount <= (k + 1) // 2
        # alpha at k(m) = beta/(1+beta)
        prefix = [0]
        for bit in pi:
            prefix.append(prefix[-1] + bit)
        bcount = 0
        for m in range(1, t_steps + 1):
            bcount += q[m - 1]
            km = kms[m]
            beta = Fraction(bcount, m)
            ok = ok and Fraction(prefix[km], km) == beta / (1 + beta)
        # 0-run at k read from psi(Q) equals v2(n_k) where fully visible
        for k, x in enumerate(vals):
            v = v2(x)
            if k + v < len(word):
                ok = ok and all(word[k + i] == 0 for i in range(v))
                ok = ok and word[k + v] == 1
    record(f'leg 2: pi(n0) = psi(Q(n0)) prefixes, no 11, ceil(k/2) '
           f'ceiling, alpha(k(m)) = beta/(1+beta), 0-run = v2; n0 <= '
           f'{bound} + 4 large, {t_steps} T-steps', ok)


# ------------------------------------------------------------ leg 3

def exp_partial(s, terms):
    """Exact partial sum sum_{i<=terms} s^i/i!, a lower bound for exp(s)
    that already dominates prod (1 + x_j) over `terms` factors with
    sum x_j = s (elementary symmetric e_i <= s^i/i!)."""
    total, term = Fraction(0), Fraction(1)
    for i in range(terms + 1):
        total += term
        term = term * s / (i + 1)
    return total


def leg3(bound=300):
    ok = True
    for n0 in list(range(1, bound + 1)) + [27, 703]:
        n, a, e = n0, 0, 0
        prod = Fraction(1)
        s = Fraction(0)
        steps = 0
        while steps < 400:
            ok = ok and 2 ** e * n == n0 * 3 ** a * prod
            ok = ok and prod <= Fraction(4, 3) ** a
            if n % 2 == 1:
                prod *= Fraction(3 * n + 1, 3 * n)
                s += Fraction(1, 3 * n)
                a += 1
            else:
                e += 1
            n = c_map(n)
            steps += 1
            if n == 1:
                break
        ok = ok and 2 ** e * n == n0 * 3 ** a * prod
        ok = ok and prod <= exp_partial(s, a)
    record(f'leg 3: de-logarithmed (ii) identity 2^e n_k = n0 3^a prod, '
           f'prod <= (4/3)^a, prod <= exp(sum 1/(3n_j)) at orbit end; n0 <= '
           f'{bound} + 27, 703, orbits to 1', ok)


# ------------------------------------------------------------ leg 4

def leg4():
    ok = True
    for n0 in (1, 2, 4):
        n, a = n0, 0
        eq_res = set()
        for k in range(0, 300):
            if n0 * 8 ** a == 2 ** k:
                eq_res.add(k % 3)
            ok = ok and abs(3 * a - k) <= 3
            if n % 2 == 1:
                ok = ok and n == 1
                a += 1
            n = c_map(n)
        ok = ok and len(eq_res) == 1
    record('leg 4: trivial cycle: every odd value is 1 (error term '
           'exactly log(4/3)), floor chain equality on one residue of k '
           'mod 3, |3a - k| <= 3', ok)


# ------------------------------------------------------------ leg 5

def cycles_of(fn, bound, cap_steps, cap_val):
    found = {}
    for n0 in range(1, bound + 1):
        seen = {}
        n, i = n0, 0
        while n not in seen and i < cap_steps and n < cap_val:
            seen[n] = i
            n = fn(n)
            i += 1
        if n in seen:
            cyc = [n]
            x = fn(n)
            while x != n:
                cyc.append(x)
                x = fn(x)
            found[min(cyc)] = cyc
    return found


def leg5(bound=20000):
    ok = True
    cc = cycles_of(c_map, bound, 10 ** 5, 10 ** 30)
    ok_c = set(cc) == {1}
    for cyc in cc.values():
        p = len(cyc)
        a = sum(x % 2 for x in cyc)
        e = p - a
        ok_c = ok_c and 2 ** e > 3 ** a and p <= 3 * a
        ok_c = ok_c and (p == 3 * a) == (min(cyc) == 1)
    record(f'leg 5: C cycles entered from n0 <= {bound}: only (1,4,2), '
           f'2^e > 3^a, p <= 3a, p = 3a iff trivial', ok_c)
    c31 = cycles_of(m31, bound, 10 ** 5, 10 ** 30)
    ok31 = set(c31) == {1, 5, 17}
    want = {1: (2, {1}), 5: (5, {5, 7}),
            17: (18, {17, 25, 37, 55, 41, 61, 91})}
    for mn, cyc in c31.items():
        p = len(cyc)
        odds = {x for x in cyc if x % 2}
        a = len([x for x in cyc if x % 2])
        e = p - a
        ok31 = ok31 and 3 ** a > 2 ** e and 6 ** a > 2 ** p
        ok31 = ok31 and want.get(mn) == (p, odds)
    record(f'leg 5: 3n-1 cycles entered from n0 <= {bound}: exactly '
           f'{{1,2}}, period 5 through 5 (odds 5,7), period 18 through 17 '
           f'(7 odds); all have 3^a > 2^e (density > log2/log6)', ok31)
    c51 = cycles_of(m51, 2000, 2000, 10 ** 40)
    ok51 = len(c51) >= 3
    for cyc in c51.values():
        p = len(cyc)
        a = sum(x % 2 for x in cyc)
        e = p - a
        ok51 = ok51 and 2 ** e > 5 ** a and 10 ** a < 2 ** p
    record(f'leg 5: 5n+1 cycles found ({sorted(c51)}): all have '
           f'2^e > 5^a, density < log2/log10', ok51)


# ------------------------------------------------------------ leg 6

def leg6():
    x = 1
    for _ in range(60):
        x *= 2
    y = 1
    for _ in range(23):
        y *= 6
    ok = str(x) == '1152921504606846976' and str(y) == '789730223053602816'
    ok = ok and x > y
    ok = ok and Fraction(23, 60) - Fraction(1, 3) == Fraction(1, 20)
    ok = ok and 6 ** 1 < 2 ** 3 and 20 < 24 and 4 < 6
    ok = ok and Fraction(3) * 2 * Fraction(10, 9) == Fraction(20, 3)
    ok = ok and Fraction(20, 3) > 6
    # e < 6: sum_{i<20} 1/i! + tail bound 2/20!
    e_up = sum(Fraction(1, __import__('math').factorial(i))
               for i in range(20)) + Fraction(2, __import__('math').factorial(20))
    ok = ok and e_up < 6
    # conditional chain with a/p < 1/2, log 6 > 1
    ok = ok and Fraction(1, 2) * Fraction(1, 3) * Fraction(1, 2 ** 71) \
        < Fraction(1, 2 ** 72)
    # log2/log3 threshold correspondence: x/(1+x) at x = L2/L3 is L2/L6
    getcontext().prec = 60
    l2, l3 = Decimal(2).ln(), Decimal(3).ln()
    l6 = Decimal(6).ln()
    x23 = l2 / l3
    print(f'      (report only) log2/log6 = {l2 / l6:.20f}; '
          f'(L2/L3)/(1+L2/L3) - L2/L6 = {x23 / (1 + x23) - l2 / l6:.3E}')
    record('leg 6: 2^60 and 6^23 digit strings, 23/60 - 1/3 = 1/20, '
           '6 < 8, 20 < 24, 4 < 6, 3*2*(10/9) = 20/3 > 6, e < 6, '
           '(1/2)(1/3)2^-71 < 2^-72', ok)


# ------------------------------------------------------------ leg 7

def leg7():
    ok = True
    words = [w for L in range(1, 5) for w in product((0, 1), repeat=L)]
    for n0 in (27, 703, 837799, 2 ** 40 - 1, 3 ** 30):
        s, n = [], n0
        for _ in range(3000):
            s.append(n % 2)
            n = c_map(n)
        for k in (50, 200, 1000, 2500):
            def freq(w, k=k):
                L = len(w)
                return Fraction(sum(1 for j in range(k)
                                    if tuple(s[j:j + L]) == w), k)
            for w in words:
                pre = freq((0,) + w) + freq((1,) + w)
                ok = ok and abs(freq(w) - pre) <= Fraction(2, k)
            ok = ok and freq((1, 1)) == 0
            ok = ok and freq((1,)) == Fraction(sum(s[:k]), k)
            ok = ok and freq((1,)) <= Fraction(1, 2) + Fraction(1, k)
    record('leg 7: empirical cylinder frequencies: invariance defect '
           '<= 2/k on words of length <= 4, f[11] = 0, f[1] = alpha_k, '
           'f[1] <= 1/2 + 1/k', ok)


def main():
    print('L31 refutation review legs')
    leg1()
    leg2()
    leg3()
    leg4()
    leg5()
    leg6()
    leg7()
    bad = [n for n, ok in RESULTS if not ok]
    print(('ALL LEGS PASS' if not bad else f'FAILED: {bad}')
          + f' ({len(RESULTS)} checks)')
    return 0 if not bad else 1


if __name__ == '__main__':
    sys.exit(main())
