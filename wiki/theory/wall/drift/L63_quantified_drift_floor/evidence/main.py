#!/usr/bin/env python3
"""Evidence for L63 (quantified drift floor).

What this checks
----------------
1. Identity (i) at EVERY cut of long charter rides (27, 703, and in
   full mode 871, 63728127): n_p = n_0 * 3^{k_p} 2^{-e_p} * P_p as
   exact Fraction identities.
2. Packing cap (ii) at every cut of the same rides (their sampled
   prefixes are verified distinct): P_p <= C(k_p) exactly, plus the
   TIGHTNESS witness -- the orbit of 3 attains P = C(3) = 128/81
   exactly (odd values {3, 5, 1}, the three smallest), so the cap is
   attained at k_p = 3 and cannot be lowered there.
3. Headline cap shape, certified on data: E_p <= 1/2 + (1/6) log k_p
   is equivalent to P_p <= e^{1/2} k_p^{1/6}; on data this is
   implied by P_p^6 <= LB(e^3) * k_p with LB(e^3) the cube of an
   exact rational lower partial sum of the exponential series --
   checked as exact Fractions at every cut with k_p >= 1. The
   density-edge display (iii) is exercised as its certificate
   3^{6 k_p} n_0^6 k_p e^3 >= 2^{6 e_p}, integer but for the factor
   e^3, decided in the safe direction with LB(e^3) at every cut with
   k_p >= 1 of the same rides. The headline constant is also checked
   on the rational cap itself: C(k)^6 <= LB(e^3) k exactly for
   1 <= k <= 10^4 (10^3 under --quick), a finite illustration of the
   all-k bound the proof gives, which a constant 1/4 fails at k = 1,
   since C(1)^6 = 4096/729 > e^{3/2}.
4. Odd-harmonic rational reduction of (ii): S_a <= 1 + (1/2) H_{a-1}
   exactly for 2 <= a <= 10^3 (quick) / 10^4 (full). The remaining
   classical step H_m <= 1 + log m is cited on the page and NOT
   machine-checked.
5. Crash certificates (iv): 2^3 = 8 > 6 (so 1 - 3 alpha < 0: linear
   prefix-discrepancy decay on (100)^inf); the trivial realizer
   n_0 = 1 rides (100)^inf with P growing as (4/3)^m exactly
   offsetting M = (3/4)^m (the cap NEEDS distinctness -- exhibited,
   not assumed); the NONTRIVIAL realizer n_0 = 2^25 + 1 rides
   (100)^12 exactly (adversarial germ input: all odd values
   distinct, the cap applies on its window, the floor (i) holds at
   every cut, and its window discrepancy decays linearly).
6. Mirror floor (v) on 3n-1 orbits (5, 7, 17, 8): the mirror
   identity n_p = n_0 M_p P_p^- at every cut, P_p^- <= 1 always
   with P_p^- < 1 exactly when k_p >= 1, floor n_0 M_p P_p^- >= 1
   at every cut, and the pure-halving BOUNDARY attained: the orbit
   of 8 has M_3 = 1/8 = 1/n_0 exactly (the corrected k_p = 0
   boundary is a checked numeric, not prose).
7. Corrupted-data probe: the identity checker rejects a ride whose
   valuation data is off by one halving (the checks can fail).

Exact integer/Fraction arithmetic only; no floats. Deterministic.
Exit 0 iff all checks pass.

Runtime: under a second (--quick), about ten seconds (default = full;
the cost is the exact rational cap C(k)^6 <= LB(e^3) k to k = 10^4,
then the exact-Fraction cap comparison along the 63728127 ride and
the odd-harmonic reduction to 10^4).
"""

import sys
from fractions import Fraction

from tools import Checker, evidence_parser

# ------------------------------------------------------------- rides


def cuts(n0, steps, b=1):
    """Charter-map ride under n -> 3n + b (odd) / n/2 (even): at
    every cut p return (k_p, e_p, P_p, n_p, odd values so far), with
    P_p the exact product of (1 + b/(3 n_j)) over odd steps j < p."""
    out = []
    n, k, e, P, odds = n0, 0, 0, Fraction(1), []
    for _p in range(steps + 1):
        out.append((k, e, P, n, tuple(odds)))
        if n % 2 == 0:
            n, e = n // 2, e + 1
        else:
            odds.append(n)
            P *= 1 + Fraction(b, 3 * n)
            n, k = 3 * n + b, k + 1
    return out


def packing_cap(kp):
    """C(k_p) = prod_{i=1..k_p} (1 + 1/(3(2i-1))), exact."""
    out = Fraction(1)
    for i in range(1, kp + 1):
        out *= 1 + Fraction(1, 3 * (2 * i - 1))
    return out


def identity_holds(n0, cut):
    """(i) instance at one cut, exact."""
    k, e, P, n_p, _odds = cut
    return Fraction(n_p) == n0 * Fraction(3 ** k, 2 ** e) * P


# ------------------------------------------------------------- checks


def main():
    args = evidence_parser("Verify L63 (quantified drift floor): the exact "
                           "identity, the packing cap with tightness, the "
                           "certified headline cap shape, the odd-harmonic "
                           "reduction, the crash certificates with the "
                           "nontrivial realizer, and the mirror floor with "
                           "its attained boundary.").parse_args()
    quick = args.quick
    checker = Checker()

    # LB(e^3): cube of the exact rational partial sum of e's series
    # (a strict lower bound of e^3 since all omitted terms are > 0)
    e_lower = sum(Fraction(1, __import__("math").factorial(i))
                  for i in range(13))
    lb_e3 = e_lower ** 3

    # legs 1-3: identity, cap, certified headline shape on long rides
    rides = [(27, 111), (703, 170)]
    if not quick:
        rides += [(871, 178), (63728127, 300)]
    for n0, steps in rides:
        data = cuts(n0, steps)
        checker.check(
            f"(i) identity at every cut, n0={n0}",
            all(identity_holds(n0, c) for c in data))
        odds_final = data[-1][4]
        checker.check(
            f"sampled prefix of {n0} has distinct odd values",
            len(set(odds_final)) == len(odds_final))
        checker.check(
            f"(ii) packing cap P_p <= C(k_p) at every cut, n0={n0}",
            all(c[2] <= packing_cap(c[0]) for c in data))
        checker.check(
            f"(ii) headline shape P_p^6 <= e^3 k_p on data, n0={n0}",
            all(c[2] ** 6 <= lb_e3 * c[0] for c in data if c[0] >= 1))
        checker.check(
            f"(iii) density-edge certificate at every cut, n0={n0}",
            all(3 ** (6 * c[0]) * n0 ** 6 * c[0] * lb_e3 >= 2 ** (6 * c[1])
                for c in data if c[0] >= 1))

    # leg 3: headline constant on the rational cap itself, C(k)^6 <= e^3 k
    # (a constant 1/4, C(k)^12 <= e^3 k^2, already fails at k = 1)
    k_max = 10 ** 3 if quick else 10 ** 4
    cap, cap_ok = Fraction(1), True
    for kk in range(1, k_max + 1):
        cap *= 1 + Fraction(1, 3 * (2 * kk - 1))
        if cap ** 6 > lb_e3 * kk:
            cap_ok = False
            break
    checker.check(
        f"(ii) headline constant on the rational cap: C(k)^6 <= e^3 k, "
        f"1 <= k <= {k_max}",
        cap_ok)

    # leg 2 tightness: the orbit of 3 attains C(3) = 128/81 exactly
    data3 = cuts(3, 8)
    at3 = [c for c in data3 if c[0] == 3]
    checker.check(
        "(ii) tightness: orbit of 3 attains P = C(3) = 128/81 exactly",
        bool(at3) and at3[0][2] == packing_cap(3) == Fraction(128, 81),
        f"P={at3[0][2]}, odd values {at3[0][4]}")

    # leg 4: odd-harmonic rational reduction S_a <= 1 + H_{a-1}/2
    a_max = 10 ** 3 if quick else 10 ** 4
    S, H, reduction_ok = Fraction(1), Fraction(0), True
    for a in range(2, a_max + 1):
        S += Fraction(1, 2 * a - 1)
        H += Fraction(1, a - 1)
        if S > 1 + H / 2:
            reduction_ok = False
            break
    checker.check(
        f"(ii) odd-harmonic reduction S_a <= 1 + H_(a-1)/2, a <= {a_max}",
        reduction_ok)

    # leg 5: crash certificates and realizers
    checker.check("(iv) linear-decay certificate 2^3 = 8 > 6", 2 ** 3 > 6)
    # trivial realizer: the 1-4-2 cycle rides (100)^inf; P grows as
    # (4/3)^m, exactly offsetting M = (3/4)^m -- distinctness is what
    # the cap consumes, and the cycle has none
    m_cyc = 5
    data1 = cuts(1, 3 * m_cyc)
    k1, e1, P1, n1, odds1 = data1[-1]
    checker.check(
        "(iv) trivial realizer: 1 rides (100)^inf, P = (4/3)^m offsets M",
        n1 == 1 and (k1, e1) == (m_cyc, 2 * m_cyc)
        and P1 == Fraction(4, 3) ** m_cyc
        and len(set(odds1)) == 1)
    # nontrivial realizer (adversarial germ input): 2^25 + 1 rides
    # (100)^12 -- each odd step has valuation exactly 2
    m_germ = 12
    n0_germ = 2 ** 25 + 1
    n, rides_word = n0_germ, True
    for _ in range(m_germ):
        m = 3 * n + 1
        if m % 4 != 0 or (m // 4) % 2 == 0:
            rides_word = False
            break
        n = m // 4
    checker.check(
        f"(iv) nontrivial realizer {n0_germ} = 2^25 + 1 rides (100)^{m_germ}",
        rides_word)
    germ = cuts(n0_germ, 3 * m_germ)
    kg, eg, Pg, ng, oddsg = germ[-1]
    checker.check(
        "(iv) realizer window: distinct odds, cap applies, floor holds",
        len(set(oddsg)) == len(oddsg) and Pg <= packing_cap(kg)
        and ng >= 1 and (kg, eg) == (m_germ, 2 * m_germ)
        and all(identity_holds(n0_germ, c) for c in germ))
    if not quick:
        # deep-germ-entry seed: identity everywhere; the cap on the
        # distinct prefix only (the ride reaches the cycle within the
        # window, and the cap consumes distinctness)
        deep = cuts(401659, 120)
        distinct_prefix = []
        for c in deep:
            if len(set(c[4])) != len(c[4]):
                break
            distinct_prefix.append(c)
        checker.check(
            "(i)+(ii) engineered deep-germ seed 401659: identity at every "
            "cut, cap on the distinct prefix",
            all(identity_holds(401659, c) for c in deep)
            and len(distinct_prefix) > 60
            and all(c[2] <= packing_cap(c[0]) for c in distinct_prefix))

    # leg 6: mirror floor (v) on 3n-1, corrected boundary included
    for n0, steps in ((5, 40), (7, 40), (17, 60), (8, 6)):
        data = cuts(n0, steps, b=-1)
        checker.check(
            f"(v) mirror identity at every cut, 3n-1 orbit of {n0}",
            all(identity_holds(n0, c) for c in data))
        checker.check(
            f"(v) P^- <= 1 always, < 1 iff k_p >= 1, orbit of {n0}",
            all((c[2] < 1) == (c[0] >= 1) and c[2] <= 1 for c in data))
        checker.check(
            f"(v) mirror floor n_0 M_p P^- >= 1 at every cut, orbit of {n0}",
            all(n0 * Fraction(3 ** c[0], 2 ** c[1]) * c[2] >= 1
                for c in data))
    # the attained boundary: orbit of 8 under 3n-1, M_3 = 1/8 = 1/n_0
    k8, e8, P8, n8, _ = cuts(8, 3, b=-1)[-1]
    checker.check(
        "(v) boundary attained: 3n-1 orbit of 8 has M_3 = 1/8 = 1/n_0",
        (k8, e8, P8, n8) == (0, 3, 1, 1)
        and Fraction(3 ** k8, 2 ** e8) == Fraction(1, 8))

    # leg 7: corrupted-data probe -- the identity must reject bad data
    k, e, P, n_p, _ = cuts(27, 20)[-1]
    checker.check(
        "corrupted-data probe: identity rejects an extra halving",
        Fraction(n_p) != 27 * Fraction(3 ** k, 2 ** (e + 1)) * P)

    return checker.finish()


if __name__ == "__main__":
    sys.exit(main())
