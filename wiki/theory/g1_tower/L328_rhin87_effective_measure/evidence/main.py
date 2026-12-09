#!/usr/bin/env python3
"""Evidence for L328 (the named effective irrationality measure).

What this checks
----------------
The claim: |log2(3) - p/q| > 1/(360 * q^(143/10)) for ALL integers p
and ALL q >= 1 -- EIM(mu, kappa, q0) = (14.3, 360, 1), two-sided,
strict; plus the G1 u=1 consumption threshold T in (294.03, 294.05)
at N = O = 10^6 (so X_f >= 2^295 kills). This file merges the
strongest checks of the author's harness and of an earlier harness
design, a provenance fact that carries no standing (the retained
independent verification record is verify/refutation_review/):

1.  Window: 2^79 < 3^50, 3^5 < 2^8, 3^2050 > 2^3249, 3^205 < 2^327,
    the two exact 1/205 floor identities, and 360 > 205 (Case A
    absorbs q = 1). Fails if any power comparison is false.
2.  Series brackets: ln 2 = 2 atanh(1/3), ln 3 = ln 2 + 2 atanh(1/5)
    as certified rational brackets with an explicit geometric tail
    bound; L3 bracket of width < 4 * 10^-60. Fails if the tail-bound
    arithmetic is wrong or the widths miss.
3.  Kappa bracket, TWO-SIDED: (8/5)^133 * ln2_hi^10 < 360^10 (kappa
    valid) AND (8/5)^133 * ln2_lo^10 > 359^10 (no hidden slack), i.e.
    (8/5)^13.3 * ln 2 in (359, 360). Fails if kappa were too small or
    padded.
4.  Continued fraction of L3 by a pure integer-monomial Gauss map --
    every partial quotient certified by raw 3^a-vs-2^b comparisons,
    NO series -- with the charter denominators 1, 2, 5, 12, 41, 53,
    306, 665, 15601 as a prefix, unimodularity at every level, and
    side alternation via the shared tools sign_log2_form (direct
    power route). Fails if the Gauss map disagrees with CF laws.
5.  Cross-route agreement: the series bracket lies strictly inside
    the last-two-convergents CF bracket, and both agree with the
    shared tools log2_enclosure -- three independent certification
    routes. Fails if ANY route has a bug.
6.  The measure on every certified convergent and semiconvergent
    (j in {1, floor(a_k/2), a_k - 1} per level), via certified
    distance lower bounds and exact 10th-power comparisons; the
    bracket side agrees with sign_log2_form on every tested rational.
7.  Battery: dense q with a p-window around q*L3 plus the 79/50 and
    8/5 seam numerators plus degenerate p in {0, 1, -1, 2q}
    (q <= 300 quick / 1500 full), and large-q spot checks up to
    q = 10^12 + 39. Fails on any rational violating the measure.
8.  Negative controls, both must be CAUGHT (the checker can fail,
    on both code paths): fake EIM(2, 3) certified VIOLATED first at
    the convergent 19/12 after PASSING q = 1, 1, 2, 5; fake
    EIM(10, 1) certified VIOLATED exactly at (p, q) = (2, 1) and
    passing q = 2, 5, 12, 41, 53 (the q0 = 1 edge path).
9.  Consistency: mu = 14.3 > 2 (Dirichlet floor), mu > 8.6155 (a
    guard: no stronger than the exponent Wu 2003's asymptotic measure
    gives), and every certified convergent with q >= 2 has certified
    local exponent < 13 (headroom).
9b. The CF-denominator control form of the statement:
    q_(k+1) < 360 * q_k^(13.3), certified exactly as
    q_(k+1)^10 < 360^10 * q_k^133 on every certified consecutive
    convergent pair.
10. The consumption threshold by TWO unrelated routes: (a) rational
    brackets of ln 10, ln 5, ln 360, ln(10^6 + 2) give T in
    (294.03, 294.05); (b) single-shot integer route
    100 T = log2(10^7980 * 360^100 * 1000002^100 * 2^53) with
    2^29403 < P < 2^29405 and bit-length pin floor(100 T) = 29404.
    Plus the safe rounding direction 2^53 * ln2_lo^100 > 1, i.e.
    53/100 > log2(1/ln 2). Fails if the claimed interval is wrong.

Exact arithmetic only (integers and Fractions; no floats anywhere,
verdict and display paths alike). Deterministic. Built on the shared
``tools`` harness (Checker transcript, standard --quick flag) and the
``tools`` exact-log routines. Exit 0 iff all checks pass.

Runtime: ~0.3 s with --quick; ~2 s full (default; denser battery,
deeper enclosure, more large-q spots). Both modes certify exactly
14 CF terms: the direct-power certification cap (exp_max) binds
before either mode's requested term count.
"""

import sys
from fractions import Fraction
from pathlib import Path

from tools import Checker, evidence_parser, log2_enclosure, sign_log2_form

MU10 = 143                    # mu = 14.3 = 143/10 exactly
KAPPA = 360
CHARTER_DENOMS = [1, 2, 5, 12, 41, 53, 306, 665, 15601]

# ---------------------------------------------------------------- #
# Certified series brackets (route 1: atanh partial sums with an    #
# explicit geometric tail bound).                                   #
# ---------------------------------------------------------------- #


def atanh_bracket(m, terms):
    """Exact rational (lo, hi) with lo < atanh(1/m) < hi, integer m >= 2.

    atanh(x) = sum_{k>=0} x^(2k+1)/(2k+1); the partial sum over
    k < terms is a strict lower bound (all terms positive), and the
    tail is < x^(2*terms+1) / ((2*terms+1)(1-x^2)) (each tail term
    x^(2k+1)/(2k+1) <= x^(2k+1)/(2*terms+1), geometric sum in x^2).
    """
    s = Fraction(0)
    for k in range(terms):
        s += Fraction(1, (2 * k + 1) * m ** (2 * k + 1))
    tail = Fraction(m * m, (m * m - 1) * (2 * terms + 1) * m ** (2 * terms + 1))
    return s, s + tail


def ln_brackets(terms):
    """Certified brackets of ln 2 and ln 3.

    ln 2 = 2 atanh(1/3) [(1+1/3)/(1-1/3) = 2]; ln 3 = ln 2 +
    2 atanh(1/5) [(1+1/5)/(1-1/5) = 3/2].
    """
    a3 = atanh_bracket(3, terms)
    a5 = atanh_bracket(5, terms)
    ln2 = (2 * a3[0], 2 * a3[1])
    ln3 = (ln2[0] + 2 * a5[0], ln2[1] + 2 * a5[1])
    return ln2, ln3


# ---------------------------------------------------------------- #
# Certified continued fraction (route 2: pure integer-monomial      #
# Gauss map; every quotient a raw 3^a-vs-2^b comparison).           #
# ---------------------------------------------------------------- #


class CFBudget(Exception):
    pass


def monomial_le_one(u, v, exp_max):
    """Exact: is 2^u * 3^v <= 1? Raises CFBudget past the exponent cap."""
    if u == 0 and v == 0:
        raise AssertionError("2^0*3^0 encountered: log2(3) rational?!")
    if u <= 0 and v <= 0:
        return True
    if u >= 0 and v >= 0:
        return False
    if max(abs(u), abs(v)) > exp_max:
        raise CFBudget
    if u > 0:                 # v < 0: 2^u <= 3^-v ?
        return 2 ** u <= 3 ** (-v)
    return 3 ** v <= 2 ** (-u)


def cf_log2_3(max_terms, exp_max=700_000):
    """Certified partial quotients of L3 = log2(3), pure integers.

    State: arg = 2^a2 3^a3 > base = 2^b2 3^b3 > 1, invariantly
    x_i = log_base(arg); term k = max j with base^j <= arg. Raises if
    fewer than 12 terms certify (fail-loud: no partial artifact).
    """
    a2, a3, b2, b3 = 0, 1, 1, 0
    terms = []
    try:
        while len(terms) < max_terms:
            j = 1
            while monomial_le_one((j + 1) * b2 - a2, (j + 1) * b3 - a3, exp_max):
                j += 1
            terms.append(j)
            a2, a3, b2, b3 = b2, b3, a2 - j * b2, a3 - j * b3
    except CFBudget:
        pass
    if len(terms) < 12:
        raise AssertionError(f"only {len(terms)} certified CF terms; floor is 12")
    return terms


def convergents_from(cf):
    """[(p_k, q_k)] plus the padded tables P, Q (P[-2]=0, P[-1]=1 shape)."""
    P, Q = [0, 1], [1, 0]
    for a in cf:
        P.append(a * P[-1] + P[-2])
        Q.append(a * Q[-1] + Q[-2])
    return list(zip(P[2:], Q[2:])), P, Q


def side_of(p, q):
    """Exact side of p/q vs L3 via the shared tools power route:
    +1 if p/q < L3, -1 if p/q > L3 (sign of -p + q*log2(3))."""
    return sign_log2_form(-p, q)


# ---------------------------------------------------------------- #
# The measure checker core (exact 10th-power comparisons).          #
# ---------------------------------------------------------------- #


def measure_check(L3_lo, L3_hi, p, q, mu10, kappa):
    """('pass'|'violated'|'undecided', side) for
    |L3 - p/q| vs 1/(kappa * q^(mu10/10)), certified via the bracket:
    a distance LOWER bound must clear delta (pass) or a distance UPPER
    bound must undercut it (violated); exact 10th powers throughout."""
    pq = Fraction(p, q)
    if pq < L3_lo:
        dlb, dub, s = L3_lo - pq, L3_hi - pq, 1
    elif pq > L3_hi:
        dlb, dub, s = pq - L3_hi, pq - L3_lo, -1
    else:
        return "undecided", 0
    k10 = Fraction(kappa) ** 10 * q ** mu10
    if dlb > 0 and dlb ** 10 * k10 > 1:
        return "pass", s
    if dub ** 10 * k10 < 1:
        return "violated", s
    return "undecided", s


# ---------------------------------------------------------------- #
# Checks.                                                          #
# ---------------------------------------------------------------- #


def check_window(checker):
    ok = 2 ** 79 < 3 ** 50 and 3 ** 5 < 2 ** 8
    ok = ok and 3 ** 2050 > 2 ** 3249 and 3 ** 205 < 2 ** 327
    ok = ok and Fraction(3249, 2050) - Fraction(79, 50) == Fraction(1, 205)
    ok = ok and Fraction(8, 5) - Fraction(327, 205) == Fraction(1, 205)
    ok = ok and KAPPA > 205
    checker.check(
        "window 79/50 < L3 < 8/5 with strict 1/205 floors (four integer "
        "power comparisons, two exact identities) and 360 > 205", ok)


def check_series(checker, ln2, ln3):
    L3_lo, L3_hi = ln3[0] / ln2[1], ln3[1] / ln2[0]
    W = Fraction(1, 10 ** 60)
    ok = 0 < ln2[0] < ln2[1] and ln2[1] - ln2[0] < W
    ok = ok and ln3[0] < ln3[1] and ln3[1] - ln3[0] < W
    ok = ok and L3_lo < L3_hi and L3_hi - L3_lo < 4 * W
    checker.check(
        "series brackets: ln 2, ln 3 certified strict, widths < 10^-60; "
        "L3 bracket width < 4*10^-60", ok)
    return L3_lo, L3_hi


def check_kappa(checker, ln2):
    A, B = ln2[1].numerator, ln2[1].denominator
    ok = 2 ** 399 * A ** 10 < 360 ** 10 * 5 ** 133 * B ** 10
    Al, Bl = ln2[0].numerator, ln2[0].denominator
    ok = ok and 2 ** 399 * Al ** 10 > 359 ** 10 * 5 ** 133 * Bl ** 10
    checker.check(
        "kappa bracket two-sided: (8/5)^13.3 * ln 2 in (359, 360) -- "
        "kappa = 360 valid with no hidden slack", ok)


def check_cf(checker, cf, conv, P, Q):
    dedup = []
    for _, q in conv:
        if not dedup or q != dedup[-1]:
            dedup.append(q)
    ok = dedup[: len(CHARTER_DENOMS)] == CHARTER_DENOMS
    ok = ok and all(
        abs(P[k + 2] * Q[k + 1] - P[k + 1] * Q[k + 2]) == 1
        for k in range(len(cf)))
    sides = [side_of(p, q) for p, q in conv]
    ok = ok and all(sides[k] != sides[k + 1] for k in range(len(sides) - 1))
    checker.check(
        f"Gauss-map CF: {len(cf)} certified terms {cf[:10]}...; charter "
        "denominators are a prefix, unimodular at every level, sides "
        "alternate under the direct power route", ok)


def check_cross_routes(checker, conv, L3_lo, L3_hi, precision):
    (pa, qa), (pb, qb) = conv[-2], conv[-1]
    if side_of(pa, qa) == 1:
        cf_lo, cf_hi = Fraction(pa, qa), Fraction(pb, qb)
    else:
        cf_lo, cf_hi = Fraction(pb, qb), Fraction(pa, qa)
    ok = cf_lo < L3_lo < L3_hi < cf_hi
    enc_lo, enc_hi = log2_enclosure(3, precision)
    ok = ok and cf_lo < enc_lo < enc_hi < cf_hi
    ok = ok and enc_lo < L3_hi and L3_lo < enc_hi   # intervals intersect
    checker.check(
        "cross-route agreement: series bracket and tools log2_enclosure "
        "both strictly inside the CF bracket and mutually consistent "
        "(three independent certification routes)", ok)


def check_convergents(checker, cf, conv, P, Q, L3_lo, L3_hi):
    tested = list(conv)
    for k in range(1, len(cf)):
        for j in sorted({1, cf[k] // 2, cf[k] - 1} - {0, cf[k]}):
            tested.append((j * P[k + 1] + P[k], j * Q[k + 1] + Q[k]))
    ok, agree = True, True
    for p, q in tested:
        r, s = measure_check(L3_lo, L3_hi, p, q, MU10, KAPPA)
        ok = ok and r == "pass"
        agree = agree and s != 0 and side_of(p, q) == s
    checker.check(
        f"EIM(14.3, 360, 1) holds on all {len(tested)} certified "
        "convergents + semiconvergents (10th-power certified lower "
        "bounds); bracket side agrees with the power route on each", ok and agree)


def check_battery(checker, L3_lo, L3_hi, full):
    qmax = 1500 if full else 300
    floor_num = L3_lo.numerator
    floor_den = L3_lo.denominator
    npts, ok = 0, True
    for q in range(1, qmax + 1):
        c = q * floor_num // floor_den
        if c != q * L3_hi.numerator // L3_hi.denominator:
            raise AssertionError(f'L3 bracket straddles an integer multiple at q={q}')
        ps = set(range(c - 3, c + 5))
        ps |= {79 * q // 50, 79 * q // 50 + 1, 8 * q // 5, 8 * q // 5 + 1}
        ps |= {0, 1, -1, 2 * q}
        for p in ps:
            r, _ = measure_check(L3_lo, L3_hi, p, q, MU10, KAPPA)
            ok = ok and r == "pass"
            npts += 1
    spots = (5000, 65537, 10 ** 6 + 3, 10 ** 9 + 7, 2 ** 40 + 1, 10 ** 12 + 39)
    for q in spots if full else spots[:3]:
        c = q * floor_num // floor_den
        for p in range(c - 2, c + 4):
            r, _ = measure_check(L3_lo, L3_hi, p, q, MU10, KAPPA)
            ok = ok and r == "pass"
            npts += 1
    checker.check(
        f"battery: the measure holds on all {npts} rationals (dense "
        f"q <= {qmax} with p-windows, window-seam numerators, degenerate "
        "p; large-q spots)", ok)


def check_controls(checker, conv, L3_lo, L3_hi):
    # fake EIM(2, 3): must pass the early convergents (q = 1, 1, 2, 5)
    # and be certified VIOLATED first at 19/12 -- the convergent path.
    n1 = [(q, measure_check(L3_lo, L3_hi, p, q, 20, 3)[0]) for p, q in conv]
    first_viol = next(((q, r) for q, r in n1 if r == "violated"), None)
    ok = first_viol == (12, "violated")
    ok = ok and [r for q, r in n1 if q in (1, 2, 5)] == ["pass"] * 4
    # fake EIM(10, 1): violated exactly at (2, 1) -- the q0 = 1 edge path.
    ok = ok and measure_check(L3_lo, L3_hi, 2, 1, 100, 1)[0] == "violated"
    ok = ok and all(
        measure_check(L3_lo, L3_hi, p, q, 100, 1)[0] == "pass"
        for p, q in conv[2:7])
    checker.check(
        "negative controls caught: fake EIM(2,3) violated first at 19/12 "
        "after passing q = 1,1,2,5; fake EIM(10,1) violated exactly at "
        "(2,1) -- both failure paths exercised", ok)


def check_consistency(checker, conv, L3_lo, L3_hi):
    mu = Fraction(MU10, 10)
    ok = mu > 2 and mu > Fraction(86155, 10000)
    for p, q in conv:
        if q < 2:
            continue
        pq = Fraction(p, q)
        dlb = (L3_lo - pq) if pq < L3_lo else (pq - L3_hi)
        ok = ok and dlb > 0 and dlb * q ** 13 > 1
    checker.check(
        "consistency: mu = 14.3 above the Dirichlet floor 2, weaker than "
        "the 8.6155 asymptotic exponent of Wu 2003; every certified convergent with "
        "q >= 2 has certified local exponent < 13", ok)


def check_cf_control(checker, conv):
    ok = all(
        q2 ** 10 < KAPPA ** 10 * q1 ** 133
        for (_p1, q1), (_p2, q2) in zip(conv, conv[1:]))
    checker.check(
        "CF-denominator control form: q_(k+1) < 360 * q_k^13.3 "
        f"(exact 10th powers) on all {len(conv) - 1} certified "
        "consecutive convergent pairs", ok)


def check_threshold(checker, ln2, ln3, terms):
    # route (a): rational brackets. T = ((399/5) ln10 + ln360 + lnN2)/ln2
    # + 53/100, with ln 10 = 3 ln 2 + 2 atanh(1/9) [8*(5/4) = 10],
    # ln 5 = ln 10 - ln 2, ln 360 = 3 ln 2 + 2 ln 3 + ln 5,
    # ln(10^6+2) = 6 ln 10 + 2 atanh(1/1000001).
    a9 = atanh_bracket(9, terms)
    a1m = atanh_bracket(1000001, 12)
    ln10 = (3 * ln2[0] + 2 * a9[0], 3 * ln2[1] + 2 * a9[1])
    ln5 = (ln10[0] - ln2[1], ln10[1] - ln2[0])
    ln360 = (3 * ln2[0] + 2 * ln3[0] + ln5[0], 3 * ln2[1] + 2 * ln3[1] + ln5[1])
    lnN2 = (6 * ln10[0] + 2 * a1m[0], 6 * ln10[1] + 2 * a1m[1])
    num = (Fraction(399, 5) * ln10[0] + ln360[0] + lnN2[0],
           Fraction(399, 5) * ln10[1] + ln360[1] + lnN2[1])
    T = (num[0] / ln2[1] + Fraction(53, 100),
         num[1] / ln2[0] + Fraction(53, 100))
    ok = Fraction(29403, 100) < T[0] and T[1] < Fraction(29405, 100)
    # route (b): single-shot integers, independent of every ln bracket.
    prod = 10 ** 7980 * 360 ** 100 * 1000002 ** 100 * 2 ** 53
    ok = ok and prod % 3 == 0                      # not a power of 2
    ok = ok and 2 ** 29403 < prod < 2 ** 29405
    ok = ok and prod.bit_length() - 1 == 29404     # floor(100 T) = 29404
    # safe rounding direction of the additive constant:
    ok = ok and 2 ** 53 * ln2[0].numerator ** 100 > ln2[0].denominator ** 100
    checker.check(
        "consumption threshold at N = O = 10^6 certified in "
        "(294.03, 294.05) by two unrelated routes (bracket + bit-length "
        "pin floor(100T) = 29404); 53/100 > log2(1/ln 2); X_f >= 2^295 "
        "kills since 295 > 294.05", ok)




def main():
    arguments = evidence_parser(
        'Verify L328 (EIM(14.3, 360, 1) for log2(3)): window, two-sided '
        'kappa bracket, triple-route L3 certification, the measure on '
        'convergents/semiconvergents/battery, planted controls, and the '
        'G1 u=1 consumption threshold by two routes.').parse_args()
    full = not arguments.quick
    checker = Checker()
    ln2, ln3 = ln_brackets(90 if full else 70)
    check_window(checker)
    L3_lo, L3_hi = check_series(checker, ln2, ln3)
    check_kappa(checker, ln2)
    cf = cf_log2_3(25 if full else 16)
    conv, P, Q = convergents_from(cf)
    check_cf(checker, cf, conv, P, Q)
    check_cross_routes(checker, conv, L3_lo, L3_hi, 250 if full else 120)
    check_convergents(checker, cf, conv, P, Q, L3_lo, L3_hi)
    check_battery(checker, L3_lo, L3_hi, full)
    check_controls(checker, conv, L3_lo, L3_hi)
    check_consistency(checker, conv, L3_lo, L3_hi)
    check_cf_control(checker, conv)
    check_threshold(checker, ln2, ln3, 90 if full else 60)
    return checker.finish()


if __name__ == "__main__":
    sys.exit(main())
