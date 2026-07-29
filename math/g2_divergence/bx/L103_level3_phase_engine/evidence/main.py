#!/usr/bin/env python3
"""Evidence for L103 (level-3 phase-average engine and its ceiling).

What this checks
----------------
1. The level-3 transfer system derived from scratch from the BX
   algebra, both gauges: the live set L3(+1) = {2,8,11,17,20,26}
   with determined child classes (1,5,7,2,4,8) mod 9; the level-2
   projection reproduces L95's tables (live sets mod 9); negation
   mod 27 carries the (-1)-system onto the (+1)-system (live sets
   and lift sets); the six lift sets partition the 18 units;
   doubling is an 18-cycle (2 is a primitive root mod 27); the
   live pattern along the doubling cycle is (N,L,N,L,N,N) x 3.
2. Floor certificate: the transfer inequality (T3) with the true
   min, verified in integers at rho_cert = 1307498/10^6 for
   eps = +1 with the pinned 18-value potential U_INT, AND for
   eps = -1 with the negation-pulled-back vector verified directly
   against the (-1)-system tables (36 integer inequalities); the
   pullback preserves the value multiset (u_min = 3978104,
   u_max = 10^7). Negative control: halving u(17) must break (T3).
3. Ceiling witness: SEL selects one valid lift per live class; the
   pinned positive integer witness V_INT satisfies
   M_SEL v <= r_hi v componentwise at r_hi = 1307500/10^6 (18
   integer inequalities).
4. Brackets and placement: rho_cert < r_hi; r_hi^64 < 2^27 (the
   ceiling is below 2^(27/64)) and rho_cert^64 < 2^27 (the gap is
   real, not rounding); gamma brackets rho_cert^10000 > 2^3867 and
   r_hi^10000 < 2^3869 (0.3867 < gamma_3, ceiling < 0.3869);
   ladder rise rho_cert > 1249866/10^6 (L95's upper bracket).
5. Constants: c0_3 = u_min/(rho_cert u_max) = 3978104/13074980 in
   (3/10, 31/100); KL-Count converted constant
   c'_3 = c0_3/rho_cert^4 in (1/10, 1) as exact Fractions (the
   conversion identity 16^gamma_3 = rho_cert^4 is exact; the
   small-x window closes since c0_3 < 1).

Exact integer/Fraction arithmetic only; no floats (the search that
produced the pinned vectors used floats and is NOT relied on -- every
load-bearing inequality is re-verified from the pinned integers).
Deterministic. Exit 0 iff all checks pass.

Runtime: ~0.05 s (--quick), ~0.2 s (default = full; the full-mode
cost is the two 10000th-power gamma-bracket comparisons, replaced
in quick mode by the matching 1000th-power brackets
rho_cert^1000 > 2^386 and r_hi^1000 < 2^387).
"""

import sys
from fractions import Fraction

from tools import Checker, evidence_parser

RHO_N, RHO_D = 1307498, 10 ** 6        # floor rate rho_cert
RHI_N, RHI_D = 1307500, 10 ** 6        # ceiling rate r_hi
SEL = {2: 19, 8: 23, 11: 25, 17: 11, 20: 4, 26: 8}
U_INT = {1: 7151017, 2: 9349946, 4: 5424262, 5: 5323739, 7: 4182975,
         8: 7092216, 10: 6960783, 11: 8892012, 13: 6475564, 14: 5469234,
         16: 4071697, 17: 10000000, 19: 6800780, 20: 9101215,
         22: 7648190, 23: 5201366, 25: 3978104, 26: 8466793}
V_INT = {1: 715101755, 2: 934994659, 4: 542426270, 5: 532373966,
         7: 418297501, 8: 709221677, 10: 696078301, 11: 889201263,
         13: 647556489, 14: 546923466, 16: 407169766, 17: 1000000001,
         19: 680078091, 20: 910121518, 22: 764819080, 23: 520136699,
         25: 397810472, 26: 846679308}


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


def t3_feasible(E, live, lifts, u, rho_n, rho_d):
    """(T3) with the true min, as integer comparisons."""
    return all(
        rho_d * (u[E[a]] + (min(u[b] for b in lifts[a]) if a in live else 0))
        >= rho_n * u[a]
        for a in u)


def main():
    arguments = evidence_parser(
        'Verify L103: the level-3 engine floor certificate, the '
        'one-step ceiling witness, the 27/64 placement, and the '
        'bracket/constant certificates.').parse_args()
    checker = Checker()

    # ------------------------------------------- 1. system derivation
    E27, live27, lifts27 = build(+1, 27)
    E27m, live27m, lifts27m = build(-1, 27)
    _, live9, _ = build(+1, 9)
    checker.check('live set (+1) = {2,8,11,17,20,26}, child classes '
                  '(1,5,7,2,4,8)',
                  sorted(live27) == [2, 8, 11, 17, 20, 26]
                  and [live27[a] for a in sorted(live27)]
                  == [1, 5, 7, 2, 4, 8])
    checker.check('level-2 projection reproduces L95: live(+1) mod 9 = '
                  '{2,8} = level-2 live set',
                  sorted(set(a % 9 for a in live27)) == [2, 8]
                  and sorted(live9) == [2, 8])
    checker.check('negation mod 27 carries the (-1)-system onto (+1) '
                  '(live sets and lift sets)',
                  sorted((-a) % 27 for a in live27m) == sorted(live27)
                  and all(sorted((-b) % 27 for b in lifts27m[a])
                          == sorted(lifts27[(-a) % 27]) for a in live27m))
    checker.check('the six lift sets partition the 18 units',
                  sorted(sum((lifts27[a] for a in sorted(live27)), []))
                  == units(27))
    checker.check('doubling is an 18-cycle mod 27 (2 primitive root)',
                  len({pow(2, k, 27) for k in range(18)}) == 18)
    cyc = [pow(2, k, 27) for k in range(18)]
    checker.check('live pattern along the doubling cycle = (N,L,N,L,N,N) x 3',
                  ['L' if a in live27 else 'N' for a in cyc]
                  == ['N', 'L', 'N', 'L', 'N', 'N'] * 3)

    # --------------------------------------------- 2. floor certificate
    checker.check('(T3)-min feasible at rho_cert, eps = +1 (18 integer '
                  'inequalities)',
                  t3_feasible(E27, live27, lifts27, U_INT, RHO_N, RHO_D))
    u_minus = {a: U_INT[(-a) % 27] for a in units(27)}
    checker.check('(T3)-min feasible at rho_cert, eps = -1, pulled-back '
                  'vector verified directly',
                  t3_feasible(E27m, live27m, lifts27m, u_minus,
                              RHO_N, RHO_D))
    checker.check('pullback preserves the value multiset; u_min = 3978104, '
                  'u_max = 10^7',
                  sorted(U_INT.values()) == sorted(u_minus.values())
                  and min(U_INT.values()) == 3978104
                  and max(U_INT.values()) == 10 ** 7)
    u_bad = dict(U_INT)
    u_bad[17] //= 2
    checker.check('negative control: halving u(17) breaks (T3) at eps = +1',
                  not t3_feasible(E27, live27, lifts27, u_bad,
                                  RHO_N, RHO_D))

    # ---------------------------------------------- 3. ceiling witness
    checker.check('SEL selects one valid lift per live class',
                  sorted(SEL) == sorted(live27)
                  and all(SEL[a] in lifts27[a] for a in SEL))
    checker.check('M_SEL v <= r_hi v in integers (18 inequalities), v > 0',
                  all(v > 0 for v in V_INT.values())
                  and all(RHI_D * (V_INT[E27[a]]
                                   + (V_INT[SEL[a]] if a in SEL else 0))
                          <= RHI_N * V_INT[a] for a in units(27)))

    # ------------------------------------------ 4. brackets + placement
    rho = Fraction(RHO_N, RHO_D)
    rhi = Fraction(RHI_N, RHI_D)
    checker.check('bracket sane: rho_cert < r_hi', rho < rhi)
    checker.check('placement: r_hi^64 < 2^27 (ceiling below 2^(27/64))',
                  rhi ** 64 < 2 ** 27)
    checker.check('placement: rho_cert^64 < 2^27 (the gap is real, not '
                  'rounding)', rho ** 64 < 2 ** 27)
    if arguments.quick:
        checker.check('gamma_3 > 0.386: rho_cert^1000 > 2^386',
                      rho ** 1000 > 2 ** 386)
        checker.check('ceiling exponent < 0.387: r_hi^1000 < 2^387',
                      rhi ** 1000 < 2 ** 387)
    else:
        checker.check('gamma_3 > 0.3867: rho_cert^10000 > 2^3867',
                      rho ** 10000 > 2 ** 3867)
        checker.check('ceiling exponent < 0.3869: r_hi^10000 < 2^3869',
                      rhi ** 10000 < 2 ** 3869)
    checker.check('ladder rises: rho_cert > level-2 upper bracket '
                  '1249866/10^6', rho > Fraction(1249866, 10 ** 6))

    # ------------------------------------------------------ 5. constants
    c0_3 = Fraction(3978104 * 10 ** 6, 10 ** 7 * RHO_N)
    checker.check('c0_3 = u_min/(rho_cert u_max) = 3978104/13074980 in '
                  '(3/10, 31/100)',
                  c0_3 == Fraction(3978104, 13074980)
                  and Fraction(3, 10) < c0_3 < Fraction(31, 100))
    c3_prime = c0_3 / rho ** 4
    checker.check("c'_3 = c0_3/rho_cert^4 in (1/10, 1) (GT conversion "
                  'exact; small-x window closes)',
                  Fraction(1, 10) < c3_prime < 1)

    return checker.finish()


if __name__ == '__main__':
    sys.exit(main())
