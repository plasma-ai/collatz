#!/usr/bin/env python3
"""Evidence for L130 (windowed ray-block level-3 engine and ceiling).

What this checks
----------------
1. The level-3 transfer system derived from scratch from the BX
   algebra, both gauges: live set L3(+1) = {2,8,11,17,20,26} with
   determined child classes (1,5,7,2,4,8) mod 9; negation mod 27
   carries the (-1)-system onto the (+1)-system; the six lift sets
   partition the 18 units; doubling is an 18-cycle.
2. Booking validity (Lemma B): the affine absorption
   (2/3)y + (4/3)C1 <= (4/3)y iff y >= 2C1 (tight at the floor),
   and the grid step 4/3 <= 2^(27/64) as the exact integer
   inequality 3^64 > 2^101.
3. Floor certificate (T3R): window P = 40, weights
   (1/q_cert)^(64p+27) at q_cert = 100477/10^5, pinned 18-value
   potential U_INT, verified componentwise in exact rationals for
   eps = +1 AND for eps = -1 with the negation-pulled-back vector
   against the (-1)-system tables (36 exact inequalities); the
   pullback preserves the value multiset (u_min = 3361877,
   u_max = 10^7).
4. Placement bigints: gamma_w > 7/16 (q_cert^1024 > 2^7);
   gamma_w > 27/64 (q_cert^4096 > 2^27); 7/16 > 0.3869 in digits
   (7*10^4 > 16*3869) and 2^(7/16) > the one-step ceiling
   1307500/10^6 ((13075/10^4)^16 < 2^7); left bracket digit
   gamma_w > 0.4393 (q_cert^640000 > 2^4393; quick mode checks the
   matching 0.439 digit q_cert^64000 > 2^439).
5. Ceiling witness: SEL (identical to L103's selection) selects one
   valid lift per live class; the pinned positive integer witness
   V_INT satisfies (M_SEL + TAIL) v < v componentwise at
   q_hi = 100488/10^5 with the exact geometric tail bound, for
   eps = +1 AND for eps = -1 (negated selection, pulled-back
   witness); q_cert < q_hi; ceiling digit 64 log2(q_hi) < 0.4495
   (q_hi^128000 < 2^899; quick mode checks the matching 0.45 digit
   q_hi^1280 < 2^9).
6. Constants: q_cert^2524 < 2^18 (frontier unwinding + small-x
   window closure) and 4 u_min > u_max, giving
   c_w = u_min/(u_max q_cert^2524) > 2^-20; GT conversion
   gamma_w < 1/2 (q_cert^128 < 2), so 16^gamma_w < 4 and
   c'_w > c_w/4 > 2^-22.
7. Negative controls: doubling u(25) breaks (T3R); q one step up
   (100489/10^5) is infeasible for U_INT; a wrong live set breaks
   the lift-set partition.

Exact integer/Fraction arithmetic only; no floats (the search that
produced the pinned vectors used floats and is NOT relied on -- every
load-bearing inequality is re-verified from the pinned integers).
Deterministic. Exit 0 iff all checks pass.

Runtime: ~1 s (--quick), ~3 s (default = full; the full-mode cost
is the two bracket-digit bigints q_cert^640000 and q_hi^128000).
"""

import sys
from fractions import Fraction

from tools import Checker, evidence_parser

Q_CERT = Fraction(100477, 10 ** 5)     # floor rate q_cert
Q_HI = Fraction(100488, 10 ** 5)       # ceiling rate q_hi
P = 40                                 # credited window length
SEL = {2: 19, 8: 23, 11: 25, 17: 11, 20: 4, 26: 8}
U_INT = {1: 6628631, 2: 8988558, 4: 4847059, 5: 4744336, 7: 3604869,
         8: 6572712, 10: 6433457, 11: 8382702, 13: 6073374,
         14: 4888277, 16: 3498720, 17: 10000000, 19: 6181841,
         20: 8723899, 22: 7374520, 23: 4558773, 25: 3361877,
         26: 8235619}
V_INT = {1: 6530386, 2: 8917597, 4: 4741988, 5: 4639608, 7: 3502028,
         8: 6475441, 10: 6335667, 11: 8282657, 13: 6001254,
         14: 4782209, 16: 3397601, 17: 10000001, 19: 6065418,
         20: 8651697, 22: 7323034, 23: 4441697, 25: 3252670,
         26: 8195038}


def units(mod):
    return [a for a in range(1, mod) if a % 3 != 0]


def build(eps, mod):
    """Transfer data from the BX algebra at level log3(mod): E-edge
    a -> 2a (BX2 exact at top level); O-child exists iff
    a == 2 eps (mod 3) (BX3), determined child class (2a - eps)/3
    mod (mod/3) (Lemma A one-level drop), live iff that class is a
    unit; the adversarial refinement set = its lifts mod `mod`."""
    E = {a: (2 * a) % mod for a in units(mod)}
    live, lifts = {}, {}
    for a in units(mod):
        if a % 3 == (2 * eps) % 3:
            c = ((2 * a - eps) // 3) % (mod // 3)
            if c % 3 != 0:
                live[a] = c
                lifts[a] = [b for b in units(mod) if b % (mod // 3) == c]
    return E, live, lifts


def ray_positions(a, live):
    """Live positions p < P along the doubling ray from class a."""
    out, x = [], a
    for p in range(P):
        if x in live:
            out.append((p, x))
        x = (2 * x) % 27
    return out


def t3r_feasible(u, q, live, lifts):
    """(T3R) with the true min over lifts, exact rationals."""
    iq = 1 / q
    w = [iq ** (64 * p + 27) for p in range(P)]
    return all(
        sum(w[p] * min(u[b] for b in lifts[x])
            for p, x in ray_positions(a, live)) >= u[a]
        for a in units(27))


def ceiling_witness_holds(v, q, live, sel):
    """(M_SEL v)(a) + TAIL < v(a) for every a, where TAIL bounds the
    untruncated p >= P contribution of any feasible system:
    each term <= (1/q)^(64p+27) v_max, summed geometrically."""
    iq = 1 / q
    w = [iq ** (64 * p + 27) for p in range(P)]
    tail = (iq ** (64 * P + 27)) / (1 - iq ** 64) * max(v.values())
    return all(
        sum(w[p] * v[sel[x]] for p, x in ray_positions(a, live)) + tail
        < v[a]
        for a in units(27))


def main():
    arguments = evidence_parser(
        'Verify L130: the windowed level-3 floor certificate (T3R), '
        'the format-ceiling witness with tail bound, the placement '
        'and bracket bigints, and the constant arithmetic.').parse_args()
    checker = Checker()

    # ------------------------------------------- 1. system derivation
    _, live27, lifts27 = build(+1, 27)
    _, live27m, lifts27m = build(-1, 27)
    checker.check('live set (+1) = {2,8,11,17,20,26}, child classes '
                  '(1,5,7,2,4,8)',
                  sorted(live27) == [2, 8, 11, 17, 20, 26]
                  and [live27[a] for a in sorted(live27)]
                  == [1, 5, 7, 2, 4, 8])
    checker.check('negation mod 27 carries the (-1)-system onto (+1) '
                  '(live sets and lift sets)',
                  sorted((-a) % 27 for a in live27m) == sorted(live27)
                  and all(sorted((-b) % 27 for b in lifts27m[a])
                          == sorted(lifts27[(-a) % 27])
                          for a in live27m))
    checker.check('the six lift sets partition the 18 units',
                  sorted(sum((lifts27[a] for a in sorted(live27)), []))
                  == units(27))
    checker.check('doubling is an 18-cycle mod 27 (2 primitive root)',
                  len({pow(2, k, 27) for k in range(18)}) == 18)

    # --------------------------------------- 2. booking (Lemma B)
    checker.check('affine absorption tight at the floor: '
                  '(2/3)y + 4/3 <= (4/3)y iff y >= 2 (C1 units)',
                  Fraction(2, 3) * 2 + Fraction(4, 3)
                  == Fraction(4, 3) * 2
                  and Fraction(2, 3) * 3 + Fraction(4, 3)
                  < Fraction(4, 3) * 3
                  and Fraction(2, 3) * Fraction(3, 2) + Fraction(4, 3)
                  > Fraction(4, 3) * Fraction(3, 2))
    checker.check('grid step valid: 3^64 > 2^101 (i.e. 4/3 <= 2^(27/64))',
                  3 ** 64 > 2 ** 101)

    # --------------------------------------- 3. floor certificate
    checker.check('(T3R) feasible at q_cert, eps = +1 (18 exact '
                  'inequalities, true min over lifts)',
                  t3r_feasible(U_INT, Q_CERT, live27, lifts27))
    u_minus = {a: U_INT[(-a) % 27] for a in units(27)}
    checker.check('(T3R) feasible at q_cert, eps = -1, pulled-back '
                  'vector verified directly',
                  t3r_feasible(u_minus, Q_CERT, live27m, lifts27m))
    checker.check('pullback preserves the value multiset; '
                  'u_min = 3361877, u_max = 10^7',
                  sorted(U_INT.values()) == sorted(u_minus.values())
                  and min(U_INT.values()) == 3361877
                  and max(U_INT.values()) == 10 ** 7)

    # ------------------------------------------- 4. placement bigints
    checker.check('gamma_w > 7/16: q_cert^1024 > 2^7',
                  Q_CERT ** 1024 > 2 ** 7)
    checker.check('gamma_w > 27/64: q_cert^4096 > 2^27',
                  Q_CERT ** 4096 > 2 ** 27)
    checker.check('digit comparisons: 7/16 > 27/64 and 7/16 > 0.3869 '
                  '(28 > 27; 7*10^4 > 16*3869)',
                  28 > 27 and 7 * 10 ** 4 > 16 * 3869)
    checker.check('2^(7/16) exceeds the one-step ceiling 1307500/10^6: '
                  '(13075/10^4)^16 < 2^7',
                  Fraction(13075, 10 ** 4) ** 16 < 2 ** 7)
    if arguments.quick:
        checker.check('left bracket digit (quick): gamma_w > 0.439 '
                      '(q_cert^64000 > 2^439)',
                      Q_CERT ** 64000 > 2 ** 439)
    else:
        checker.check('left bracket digit: gamma_w > 0.4393 '
                      '(q_cert^640000 > 2^4393)',
                      Q_CERT ** 640000 > 2 ** 4393)

    # --------------------------------------------- 5. ceiling witness
    checker.check('SEL selects one valid lift per live class (and is '
                  "L103's selection, format-stable)",
                  sorted(SEL) == sorted(live27)
                  and all(SEL[a] in lifts27[a] for a in SEL))
    checker.check('ceiling witness: (M_SEL + TAIL) v < v componentwise '
                  'at q_hi, eps = +1, v > 0',
                  all(v > 0 for v in V_INT.values())
                  and ceiling_witness_holds(V_INT, Q_HI, live27, SEL))
    sel_m = {(-a) % 27: (-b) % 27 for a, b in SEL.items()}
    v_minus = {a: V_INT[(-a) % 27] for a in units(27)}
    checker.check('eps = -1 ceiling: negated selection valid, '
                  'pulled-back witness verified directly',
                  all(sel_m[a] in lifts27m[a] for a in live27m)
                  and ceiling_witness_holds(v_minus, Q_HI, live27m,
                                            sel_m))
    checker.check('bracket orientation: q_cert < q_hi', Q_CERT < Q_HI)
    if arguments.quick:
        checker.check('ceiling digit (quick): 64 log2(q_hi) < 0.45 '
                      '(q_hi^1280 < 2^9)',
                      Q_HI ** 1280 < 2 ** 9)
    else:
        checker.check('ceiling digit: 64 log2(q_hi) < 0.4495 '
                      '(q_hi^128000 < 2^899; 899*64/128000 = 0.4495)',
                      Q_HI ** 128000 < 2 ** 899)

    # ------------------------------------------------ 6. constants
    checker.check('frontier unwinding: q_cert^2524 < 2^18 '
                  '(2524 = max edge gain 64*39 + 27, plus one grid '
                  'unit; also closes the small-x window)',
                  64 * (P - 1) + 27 == 2523
                  and Q_CERT ** 2524 < 2 ** 18)
    c_w = Fraction(min(U_INT.values()), 10 ** 7) / Q_CERT ** 2524
    checker.check('c_w = u_min/(u_max q_cert^2524) > 2^-20 '
                  '(via 4 u_min > u_max)',
                  4 * min(U_INT.values()) > max(U_INT.values())
                  and c_w > Fraction(1, 2 ** 20))
    checker.check("GT conversion: gamma_w < 1/2 (q_cert^128 < 2), so "
                  "16^gamma_w < 4 and c'_w > c_w/4 > 2^-22",
                  Q_CERT ** 128 < 2
                  and c_w / 4 > Fraction(1, 2 ** 22))

    # ----------------------------------------- 7. negative controls
    u_bad = dict(U_INT)
    u_bad[25] *= 2
    checker.check('negative control: doubling u(25) breaks (T3R)',
                  not t3r_feasible(u_bad, Q_CERT, live27, lifts27))
    checker.check('negative control: q one step up (100489/10^5) is '
                  'infeasible for U_INT',
                  not t3r_feasible(U_INT, Fraction(100489, 10 ** 5),
                                   live27, lifts27))
    bad_live = sorted(set(live27) - {2} | {5})
    checker.check('negative control: a wrong live set (2 -> 5) breaks '
                  'the lift-set cover',
                  sorted(sum((lifts27[a] for a in bad_live
                              if a in lifts27), []))
                  != units(27))

    return checker.finish()


if __name__ == '__main__':
    sys.exit(main())
