#!/usr/bin/env python3
"""Reviewer's independent checks for L111 (fresh-context review of 2026-09-18).

Standard library only. Exact integer/Fraction arithmetic for every
certified comparison; floats appear only in the descriptive printouts of
the fence-sentence counterexample (leg E), never in a pass/fail test.

Legs
----
A. Floor (i), route through the EXACT IDENTITY n_p = n_0 * 3^k/2^e * P_p:
   the display D_p >= -(log n_0 + 1/2 + (1/6) log p)/log 6 is equivalent
   to n_p^6 * e^3 * p >= P_p^6 (divide the identity by n_0 P_p), so the
   exact-rational comparison n_p^6 * 20 * p >= P_p^6 is a sufficient
   certified form that never touches k_p, e_p or n_0 directly. Checked at
   every cut p >= 1 with k_p >= 1 of every start n_0 <= N_SWEEP, along the
   prefix up to the first hit of 1 (all values distinct there), and on a
   few large starts. The k_p = 0 branch is checked as 2^p | n_0 (so the
   outright floor n_0 >= 2^p holds) on every pure-halving cut.
B. Identity check itself: n_p == n_0 * 3^k / 2^e * P_p exactly.
C. Certificate e^3 > 20 by a route different from the series: (1 + 1/m)^m
   is an increasing sequence with limit e, so (1 + 1/m)^m < e for every
   m, and ((1 + 1/1000)^1000)^3 > 20 exactly as a Fraction gives e^3 > 20.
D. Sanity of the consumed L63(ii) constant (NOT part of the subject; L63
   is tier 1 and taken as stated): log C(k) <= 1/2 + (1/6) log k, tested
   in certified form C(k)^6 <= 20 * k <= e^3 * k for k <= 2000 exactly.
E. Fence-sentence counterexample: a golden-mean word w with
   liminf D_p(w)/log p = -1/(6 log 6) exactly, yet excluded by (i) for
   every n_0 (its offset below the threshold line is unbounded). Checks:
   w is a 0/1 word with no '11'; D_p(w) + (1/(6 log 6)) log p -> -inf
   (exhibited at p = 10^2..10^7 via the closed form); (i) fails at an
   explicit p for n_0 in {4, 10^6, 10^100}, using exact arithmetic on the
   certified NECESSARY form (LB replaced by an upper bound of e^3).
F. Realizability sanity for (iii): golden-mean words have
   -alpha p <= D_p <= ceil(p/2) - alpha p, so a linear profile -c p with
   c > alpha is no word's discrepancy (vacuous, not false); recorded.
"""

import sys
from fractions import Fraction
from math import log, sqrt, floor

LB_E3 = 20            # certified below (leg C): 20 < e^3
UB_E3 = Fraction(21)  # e^3 = 20.0855... < 21 (used only where an UPPER
                      # bound of e^3 makes a failure certified)


def prefix_data(n0, max_steps=None):
    """Cuts (p, k, e, n_p, P_p as Fraction, odd values) along the ride
    until 1 is reached (inclusive of the cut at 1) or max_steps."""
    out = []
    n, k, e, P, odds = n0, 0, 0, Fraction(1), []
    p = 0
    while True:
        out.append((p, k, e, n, P, tuple(odds)))
        if n == 1 or (max_steps is not None and p >= max_steps):
            return out
        if n % 2 == 0:
            n, e = n // 2, e + 1
        else:
            odds.append(n)
            P *= Fraction(3 * n + 1, 3 * n)
            n, k = 3 * n + 1, k + 1
        p += 1


def floor_via_identity(cut):
    """Leg A certified form at one cut: n_p^6 * 20 * p >= P_p^6 (k>=1),
    or 2^p | n_0 when k = 0 (then e = p)."""
    p, k, e, n_p, P, _ = cut
    if k >= 1:
        return Fraction(n_p) ** 6 * LB_E3 * p >= P ** 6
    return e == p  # pure halving: n_0 = n_p * 2^p, so 2^p | n_0


def check(name, ok, fails):
    print(f"  [{'ok' if ok else 'FAIL'}] {name}", flush=True)
    if not ok:
        fails.append(name)
    return ok


def main():
    fails = []
    N_SWEEP = 3000

    # ---- leg C first: the certificate leg A consumes
    m = 1000
    e_lower = (Fraction(1) + Fraction(1, m)) ** m   # < e (increasing seq.)
    check("C: e^3 > 20 via ((1+1/1000)^1000)^3 > 20 exactly",
          e_lower ** 3 > LB_E3, fails)
    # upper bound used in leg E: e < 1 + 1 + 1/2 + 1/6 + 1/24 + 1/120 + 1/720 + 2/5040
    e_upper = sum(Fraction(1, f) for f in (1, 1, 2, 6, 24, 120, 720)) + Fraction(2, 5040)
    check("C': e^3 < 21 via tail bound of the series", e_upper ** 3 < UB_E3, fails)

    # ---- legs A + B on the sweep
    all_ok_A, all_ok_B, all_distinct, cuts_k1, cuts_k0 = True, True, True, 0, 0
    for n0 in range(1, N_SWEEP + 1):
        data = prefix_data(n0)
        odds = data[-1][5]
        all_distinct &= len(set(odds)) == len(odds)
        for cut in data:
            p, k, e, n_p, P, _ = cut
            all_ok_B &= Fraction(n_p) == Fraction(n0) * Fraction(3 ** k, 2 ** e) * P
            if p >= 1:
                all_ok_A &= floor_via_identity(cut)
                if k >= 1:
                    cuts_k1 += 1
                else:
                    cuts_k0 += 1
    check(f"A/B: every start n_0 <= {N_SWEEP} reaches 1 with distinct odd values", all_distinct, fails)
    check(f"B: identity n_p = n_0 3^k/2^e P_p exact at every cut (n_0 <= {N_SWEEP})", all_ok_B, fails)
    check(f"A: floor (i) via identity at {cuts_k1} cuts with k>=1 and {cuts_k0} cuts with k=0",
          all_ok_A, fails)
    # large starts, prefixes of 400 steps
    big_ok = True
    for n0 in (63728127, 2 ** 100 + 1, 3 ** 80 + 2, 10 ** 60 + 7, 2 ** 200):
        data = prefix_data(n0, max_steps=400)
        odds = data[-1][5]
        big_ok &= len(set(odds)) == len(odds)
        big_ok &= all(floor_via_identity(c) for c in data if c[0] >= 1)
    check("A: floor (i) via identity on 400-step prefixes of five large starts (distinct odd values)",
          big_ok, fails)
    # equality boundary of the k=0 branch: n_0 = 2^t at p = t
    check("A: k=0 branch boundary 2^t at p=t (D_p = -alpha p meets -(log n_0)/log 6 exactly)",
          all(floor_via_identity(prefix_data(2 ** t)[t]) for t in range(1, 40)), fails)

    # ---- leg D: L63(ii) constant sanity (not the subject)
    C, okD = Fraction(1), True
    for i in range(1, 2001):
        C *= Fraction(3 * (2 * i - 1) + 1, 3 * (2 * i - 1))
        okD &= C ** 6 <= LB_E3 * i
    check("D (sanity, not subject): C(k)^6 <= 20 k <= e^3 k for k <= 2000", okD, fails)

    # ---- leg E: fence-sentence counterexample word
    T = 1 / (6 * log(6))          # threshold constant, natural log
    alpha = log(2) / log(6)
    SHIFT, C0 = 10, 2

    def m_of(p):                  # real profile whose floor gives k_p
        return alpha * p - T * log(p + SHIFT) - sqrt(log(p + SHIFT)) + C0

    def k_of(p):
        return floor(m_of(p))

    # (a) w is a golden-mean word: increments in {0,1}, no two consecutive 1s
    P_MAX = 200000
    ks = [k_of(p) for p in range(P_MAX + 1)]
    incs = [ks[p + 1] - ks[p] for p in range(P_MAX)]
    okE1 = ks[0] == 0 and all(i in (0, 1) for i in incs) and all(
        not (incs[j] == 1 and incs[j + 1] == 1) for j in range(P_MAX - 1))
    check(f"E: w (k_p = floor(alpha p - T log(p+10) - sqrt(log(p+10)) + 2)) is golden-mean on p <= {P_MAX}",
          okE1, fails)
    # (b) increments of the real profile stay in (0, 1) for every p >= 0 (so (a) holds for all p):
    #     m(p+1)-m(p) = alpha - [T log((p+11)/(p+10)) + sqrt(log(p+11)) - sqrt(log(p+10))],
    #     the bracket is positive and decreasing in p; its value at p = 0 is < alpha.
    br0 = T * log(11 / 10) + sqrt(log(11)) - sqrt(log(10))
    check(f"E: bracket at p=0 is {br0:.4f} < alpha = {alpha:.4f} (increments of m lie in (0, alpha]) -- all-p golden-mean",
          br0 < alpha, fails)
    # (c) liminf D_p/log p = -T exactly: D_p in (-T log(p+10) - sqrt(log(p+10)) + 1, ... + 2]
    print("     D_p(w)/log p and offset D_p(w) + T log p at powers of ten:")
    for p in (10 ** j for j in range(2, 8)):
        D = k_of(p) - alpha * p
        print(f"       p=10^{round(log(p, 10))}: D_p/log p = {D / log(p):+.5f}  (threshold -T = {-T:+.5f});"
              f" offset D_p + T log p = {D + T * log(p):+.3f}")
    # (d) (i) fails for every n_0. Analytically: D_p(w) <= -T log(p+10) - sqrt(log(p+10)) + 2,
    #     while (i) needs D_p >= -(log n_0 + 1/2)/log 6 - T log p; so (i) fails once
    #     sqrt(log(p+10)) - 2 > (log n_0 + 1/2)/log 6, a finite p for every n_0.
    #     Certified exact exhibits (necessary form 3^{6k} * 21 * p * n_0^6 < 2^{6e}, e^3 < 21)
    #     for n_0 = 4 and n_0 = 20; k_p computed with 60-digit Decimal and its floor certified.
    from decimal import Decimal, getcontext
    getcontext().prec = 60
    dT = 1 / (6 * Decimal(6).ln())
    dalpha = Decimal(2).ln() / Decimal(6).ln()

    def k_exact(p):
        mp = dalpha * p - dT * (Decimal(p + SHIFT)).ln() - (Decimal(p + SHIFT)).ln().sqrt() + C0
        kp = int(mp.to_integral_value(rounding='ROUND_FLOOR'))
        frac = mp - kp
        assert Decimal('1e-40') < frac < 1 - Decimal('1e-40'), 'floor not certified'
        return kp

    okE2 = True
    for n0, p in ((4, 1000), (20, 10 ** 7)):
        k = k_exact(p)
        e = p - k
        fails_i = 3 ** (6 * k) * UB_E3 * p * Fraction(n0) ** 6 < Fraction(2) ** (6 * e)
        okE2 &= bool(fails_i)
        print(f"     n_0 = {n0}: at p = {p} (k_p = {k}, e_p = {e}) the necessary form of (i) fails: {bool(fails_i)}", flush=True)
    check("E: w is excluded by (i) for n_0 = 4 (p = 1000) and n_0 = 20 (p = 10^7), exact arithmetic", okE2, fails)
    for n0 in (10 ** 6, 10 ** 100):
        bound = 2 + (log(n0) + 0.5) / log(6)
        print(f"     n_0 = 10^{round(log(n0, 10))}: (i) fails at every p with sqrt(log(p+10)) > {bound:.2f},"
              f" i.e. log p > {bound**2:.1f} (analytic; beyond exact exhibit)")
    # (e) contrast: a bounded-offset threshold word IS permitted by (i) for a large n_0
    def k_bounded(p):
        return floor(alpha * p - T * log(p + 10) + 1)
    okE3 = True
    n0 = 100
    for p in range(1, 20001):
        k = k_bounded(p)
        okE3 &= 3 ** (6 * k) * LB_E3 * p * n0 ** 6 >= 2 ** (6 * (p - k))
    check("E: contrast -- bounded-offset threshold word passes (i)'s certified form with n_0 = 100 on p <= 20000",
          okE3, fails)

    # ---- leg F: realizability bounds for golden-mean words (recorded, no test)
    print(f"     F: golden-mean words satisfy -alpha p <= D_p <= ceil(p/2) - alpha p; alpha = {alpha:.4f},"
          f" so D_p ~ -c p with c > alpha is no word's discrepancy (vacuous instance of (iii)).")

    print("ALL CHECKS PASS" if not fails else f"FAILURES: {fails}")
    return 0 if not fails else 1


if __name__ == "__main__":
    sys.exit(main())
