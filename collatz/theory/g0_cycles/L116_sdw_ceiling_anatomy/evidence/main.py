#!/usr/bin/env python3
"""Evidence for L116 (SdW ceiling anatomy).

What this checks
----------------
1. Constants of record, two-sided: certified enclosures of
   c* = 13.3*(0.46057/ln 2) + 1 - log_2 3 (pin 8.25238 < c* <
   8.25239, claim-level c* < 8.26) and c_2 = c* + log_2 3 < 9.8374,
   including the 8.8373-prefix intermediate line -- and that the
   pre-correction transcription values 8.837337/8.252375 fall
   OUTSIDE the enclosures.
2. The 0.46057 rounding-direction certificate: 0.46056 <
   ln(log_2 3) and ln(log_2 3) + ln(1.000001) < 0.46057 (the
   printed constant rounds UP and absorbs the fudge) -- plus the
   floor-hypothesis arithmetic of part B, Step 4: the rounding
   budget enclosed in (9.2e-6, 9.3e-6), absorption holding at
   x_min = 3.3e4 and failing at 3.0e4, the printed 1.000001-grade
   fudge bracketed at x_min ~ 3.0e5, and the floor-free constant
   c*_free = 13.3 + 1 - log_2 3 pinned in (12.71503, 12.71504).
3. The step-2 chain on seeded synthetic run-condition data: the
   orbit valuation formula T^j(z) + 1 = 3^j 2^(k-j) u on random odd
   starts, and 2^K <= prod (z_i + 1) <= (2 z_max)^m on random
   admissible minima tuples.
4. Cousin sign audit: the three negative integer T-cycles through
   -1, -5, -17 -- run conditions hold verbatim at negative run
   starts, the flat inequality (log_2 form, on |z|) is satisfied,
   and the z = -1 degeneracy v_2(0) = infinity is logged.
5. Flat-fixpoint instance m = 100, R = 1: the crossover K* of
   K = m(14.3 log_2 K + c*) is enclosed in (20900, 21700), against
   the same-m family tower ceiling 1.4784*100*delta^100 enclosed in
   (1.4e22, 1.5e22).
6. Range-split bootstrap certificates (the corrected form): both
   printed ceilings stay below 2^(2m) -- exact base cases at m = 91
   (1.4784 m delta^m < 2^(2m), rational delta upper bound certified
   by an integer power comparison) and m = 515620 (log form), with
   ratio-monotone propagation delta*(m+1)/m < 4 upward.
7. Floor-window crossover, two-sided: against the conditional
   1.375e11 floor at spread R = m, the flat window is closed at
   m = 2.3e8 and open at m = 2.6e8 (so m* lies in (2.3e8, 2.6e8)),
   and the window contains K = 2m for every m in a sweep.

Exact arithmetic only (int / fractions.Fraction; certified series
enclosures for ln; integer power comparisons for delta bounds; no
floats in any check). Deterministic (seeded). Exit 0 iff all pass.

Runtime: < 5 s.
"""

import random
import sys
from fractions import Fraction

from tools import Checker, evidence_parser

# certified enclosure precision: series tails below 2^-PREC
PREC = 160
SEED = 20260723


def atanh_enclosure(x, terms):
    """Certified [lo, hi] for atanh(x), 0 < x < 1 rational: partial
    sum plus the exact geometric tail bound
    x^(2m+1) / ((2m+1)(1-x^2))."""
    x = Fraction(x)
    partial = Fraction(0)
    for i in range(terms):
        partial += x ** (2 * i + 1) / (2 * i + 1)
    tail = x ** (2 * terms + 1) / ((2 * terms + 1) * (1 - x * x))
    return partial, partial + tail


# ln 2 = 2 atanh(1/3), ln 3 = 2 atanh(1/2); enough terms for 2^-PREC
LN2_LO, LN2_HI = (2 * v for v in atanh_enclosure(Fraction(1, 3), PREC))
LN3_LO, LN3_HI = (2 * v for v in atanh_enclosure(Fraction(1, 2), PREC))
# log_2 3 enclosure (directional division)
LOG23_LO, LOG23_HI = LN3_LO / LN2_HI, LN3_HI / LN2_LO


def ln_enclosure(x, terms=90):
    """Certified [lo, hi] for ln(x), rational x > 0: peel powers of
    two so the mantissa r lies in [1, 2), then ln r = 2 atanh(t),
    t = (r-1)/(r+1) < 1/3."""
    x = Fraction(x)
    a = 0
    while x >= 2:
        x /= 2
        a += 1
    while x < 1:
        x *= 2
        a -= 1
    t = (x - 1) / (x + 1)
    if t == 0:
        r_lo = r_hi = Fraction(0)
    else:
        r_lo, r_hi = (2 * v for v in atanh_enclosure(t, terms))
    if a >= 0:
        return a * LN2_LO + r_lo, a * LN2_HI + r_hi
    return a * LN2_HI + r_lo, a * LN2_LO + r_hi


def log2_enclosure(x):
    """Certified [lo, hi] for log_2(x), rational x > 0."""
    lo, hi = ln_enclosure(x)
    # directional: a possibly-negative lower end divides by LN2_LO
    return (lo / LN2_LO if lo < 0 else lo / LN2_HI,
            hi / LN2_LO if hi > 0 else hi / LN2_HI)


# constants of record
COEF = Fraction(133, 10) * Fraction(46057, 100000)  # 13.3 * 0.46057
INTER_LO, INTER_HI = COEF / LN2_HI, COEF / LN2_LO   # 8.8373-prefix
C2_LO, C2_HI = INTER_LO + 1, INTER_HI + 1
CSTAR_LO, CSTAR_HI = C2_LO - LOG23_HI, C2_HI - LOG23_LO


def t_step(x):
    """Shortcut map T."""
    return (3 * x + 1) // 2 if x % 2 else x // 2


def v2(x):
    """2-adic valuation of nonzero x."""
    k = 0
    while x % 2 == 0:
        x //= 2
        k += 1
    return k


def t_cycle(start):
    """The T-orbit of start back to itself (start must be cyclic)."""
    orbit, x = [start], t_step(start)
    while x != start:
        orbit.append(x)
        x = t_step(x)
    return orbit


def run_starts(orbit):
    """(z_i, k_i) run decomposition of a cyclic T-orbit: odd
    elements whose cyclic predecessor is even, with odd-run length."""
    n = len(orbit)
    starts = []
    for i, x in enumerate(orbit):
        if x % 2 != 0 and orbit[(i - 1) % n] % 2 == 0:
            k = 0
            while orbit[(i + k) % n] % 2 != 0:
                k += 1
            starts.append((x, k))
    return starts


def flat_log2_form_holds(k_odd, m, spread):
    """Certified check of the flat inequality in log_2 form:
    K/m < log_2 R + 14.3 log_2 K + c* (using lower enclosure ends,
    so a pass is a certificate)."""
    r_lo, _ = log2_enclosure(spread)
    k_lo, _ = log2_enclosure(k_odd)
    return Fraction(k_odd, m) < r_lo + Fraction(143, 10) * k_lo + CSTAR_LO


def main():
    parser = evidence_parser('Verify the L116 SdW ceiling anatomy '
                             'constants, chain, and enclosures.')
    parser.parse_args()
    checker = Checker()
    rng = random.Random(SEED)

    # 1. constants of record, two-sided
    checker.check('c* enclosure pins 8.25238 < c* < 8.25239',
                  Fraction(825238, 100000) < CSTAR_LO
                  and CSTAR_HI < Fraction(825239, 100000))
    checker.check('claim-level bound c* < 8.26',
                  CSTAR_HI < Fraction(826, 100))
    checker.check('c_2 enclosure: 9.83734 < c_2 < 9.8374',
                  Fraction(983734, 100000) < C2_LO
                  and C2_HI < Fraction(98374, 10000))
    checker.check('intermediate line 8.837345 < 13.3*0.46057/ln 2 '
                  '< 8.837346',
                  Fraction(8837345, 1000000) < INTER_LO
                  and INTER_HI < Fraction(8837346, 1000000))
    checker.check('pre-correction 8.837337 falls OUTSIDE (below) '
                  'the intermediate enclosure',
                  Fraction(8837337, 1000000) < INTER_LO)
    checker.check('pre-correction 8.252375 falls OUTSIDE (below) '
                  'the c* enclosure',
                  Fraction(8252375, 1000000) < CSTAR_LO)
    checker.check('identity c_2 - log_2 3 = c* (by definition, '
                  'enclosure-consistent)',
                  C2_LO - LOG23_HI == CSTAR_LO
                  and C2_HI - LOG23_LO == CSTAR_HI)

    # 2. rounding-direction certificate for 0.46057
    lnd_lo, lnd_hi = ln_enclosure(LOG23_LO)[0], ln_enclosure(LOG23_HI)[1]
    checker.check('0.46056 < ln(log_2 3)',
                  Fraction(46056, 100000) < lnd_lo)
    checker.check('ln(log_2 3) + ln(1.000001) < 0.46057 '
                  '(rounds up, absorbs the fudge; ln(1+x) < x)',
                  lnd_hi + Fraction(1, 10 ** 6)
                  < Fraction(46057, 100000))

    # 2b. floor-hypothesis arithmetic of part B, Step 4: the rounding
    # budget, the x_min absorption thresholds, and the floor-free c*
    budget_lo = Fraction(46057, 100000) - lnd_hi
    budget_hi = Fraction(46057, 100000) - lnd_lo
    checker.check('rounding budget 0.46057 - ln(log_2 3) enclosed '
                  'in (9.2e-6, 9.3e-6)',
                  Fraction(92, 10 ** 7) < budget_lo
                  and budget_hi < Fraction(93, 10 ** 7))
    ln3_lo, ln3_hi = ln_enclosure(Fraction(3))
    checker.check('absorption holds at x_min = 3.3e4: '
                  '1/(3 x_min ln 3) < budget',
                  Fraction(1, 3 * 33000) / ln3_lo < budget_lo)
    checker.check('absorption fails at x_min = 3.0e4 (the 3.3e4 '
                  'threshold is honest, not slack)',
                  Fraction(1, 3 * 30000) / ln3_hi > budget_hi)
    checker.check('printed 1.000001-grade fudge corresponds to '
                  'x_min ~ 3.0e5: absorbed at 3.1e5, not at 2.9e5',
                  Fraction(1, 3 * 310000) / ln3_lo
                  < Fraction(1, 10 ** 6) - Fraction(1, 2 * 10 ** 12)
                  and Fraction(1, 3 * 290000) / ln3_hi
                  > Fraction(1, 10 ** 6))
    cfree_lo = Fraction(143, 10) - LOG23_HI
    cfree_hi = Fraction(143, 10) - LOG23_LO
    checker.check('floor-free constant c*_free = 13.3 + 1 - log_2 3 '
                  'enclosed in (12.71503, 12.71504), below 12.72',
                  Fraction(1271503, 100000) < cfree_lo
                  and cfree_hi < Fraction(1271504, 100000)
                  and cfree_hi < Fraction(1272, 100))

    # 3. step-2 chain on seeded synthetic run-condition data
    ok = True
    for _ in range(200):
        k = rng.randrange(1, 12)
        u = 2 * rng.randrange(0, 1 << 20) + 1
        z = (1 << k) * u - 1  # odd start with v_2(z+1) = k
        x = z
        for j in range(k + 1):
            if x + 1 != 3 ** j * 2 ** (k - j) * u:
                ok = False
            if j < k and x % 2 == 0:
                ok = False  # run must stay odd through j = k-1
            x = t_step(x)
        if v2(z + 1) != k:
            ok = False
    checker.check('orbit valuation formula T^j(z)+1 = 3^j 2^(k-j) u '
                  'on 200 seeded runs', ok)
    ok = True
    for _ in range(200):
        m = rng.randrange(1, 9)
        tuples = []
        for _ in range(m):
            k = rng.randrange(1, 10)
            u = 2 * rng.randrange(0, 1 << 24) + 1
            tuples.append(((1 << k) * u - 1, k))
        k_odd = sum(k for _, k in tuples)
        prod = 1
        for z, _ in tuples:
            prod *= z + 1
        z_max = max(z for z, _ in tuples)
        if not (2 ** k_odd <= prod <= (2 * z_max) ** m):
            ok = False
    checker.check('run-condition product chain 2^K <= prod(z_i+1) '
                  '<= (2 z_max)^m on 200 seeded tuples', ok)

    # 4. cousin sign audit (-1, -5, -17 integer T-cycles)
    for start, want_k, want_m in ((-1, 1, 1), (-5, 2, 1), (-17, 7, 2)):
        orbit = t_cycle(start)
        k_odd = sum(1 for x in orbit if x % 2)
        starts = run_starts(orbit)
        if start == -1:
            # z = -1: v_2(z+1) = v_2(0) = infinity -- the run
            # condition 2^k | 0 is vacuous at every k (degenerate).
            checker.check('cousin -1: all-odd cycle, no run start; '
                          'v_2(0) = inf degeneracy logged',
                          k_odd == 1 and not starts)
            spread, m = Fraction(1), 1
        else:
            cond = all(v2(z + 1) == k for z, k in starts)
            checker.check(f'cousin {start}: run condition verbatim '
                          f'at negative run starts (m = {want_m})',
                          cond and len(starts) == want_m
                          and k_odd == want_k)
            mags = [abs(z) for z, _ in starts]
            spread, m = Fraction(max(mags), min(mags)), len(starts)
        checker.check(f'cousin {start}: flat inequality (log_2 '
                      'form, on |z|) satisfied',
                      flat_log2_form_holds(k_odd, m, spread))

    # 5. flat-fixpoint instance m = 100, R = 1
    m = 100
    lo_k, hi_k = 20900, 21700
    lo2 = log2_enclosure(lo_k)[0]
    checker.check('m=100 R=1: window still open at K = 20900 '
                  '(20900 < K*)',
                  Fraction(lo_k, m)
                  < Fraction(143, 10) * lo2 + CSTAR_LO)
    hi2 = log2_enclosure(hi_k)[1]
    checker.check('m=100 R=1: window crossed at K = 21700 '
                  '(K* < 21700)',
                  Fraction(hi_k, m)
                  > Fraction(143, 10) * hi2 + CSTAR_HI)
    # rational delta bounds certified by integer power comparisons
    d_lo, d_hi = Fraction(15849, 10000), Fraction(15850, 10000)
    checker.check('delta bounds by integer powers: 2^15849 < '
                  '3^10000 < 2^15850',
                  2 ** 15849 < 3 ** 10000 < 2 ** 15850)
    ceiling_lo = Fraction(14784, 10000) * 100 * d_lo ** 100
    ceiling_hi = Fraction(14784, 10000) * 100 * d_hi ** 100
    checker.check('m=100 tower ceiling 1.4784*100*delta^100 '
                  'enclosed in (1.4e22, 1.5e22)',
                  Fraction(14, 10) * 10 ** 22 < ceiling_lo
                  and ceiling_hi < Fraction(15, 10) * 10 ** 22)

    # 6. range-split bootstrap certificates (corrected F-B1 form)
    m = 91
    checker.check('bootstrap base m = 91: 1.4784 m delta^m < 2^(2m)',
                  Fraction(14784, 10000) * m * d_hi ** m
                  < Fraction(2 ** (2 * m)))
    checker.check('ratio-monotone propagation: delta * 92/91 < 4 '
                  '(each m -> m+1 step grows RHS/LHS)',
                  d_hi * Fraction(92, 91) < 4)
    # m = 515620 base in log form: log_2(15.109 m) + m log_2 delta
    # < 2m, using the certified log_2 delta < 0.66447
    log2d_hi = lnd_hi / LN2_LO
    checker.check('certified log_2 delta < 0.66447',
                  log2d_hi < Fraction(66447, 100000))
    m = 515620
    checker.check('bootstrap base m = 515620 (log form): '
                  '15.109 m < 2^23 and 23 + m log_2 delta < 2m',
                  Fraction(15109, 1000) * m < 2 ** 23
                  and 23 + m * log2d_hi < 2 * m)

    # 7. floor-window crossover, two-sided (R = m, floor 1.375e11)
    floor = Fraction(1375, 10) * 10 ** 9

    def window_edge(m, k):
        """RHS of the flat inequality at spread R = m: certified
        (lo, hi) of m*(log_2 m + 14.3 log_2 K + c*)."""
        m_lo, m_hi = log2_enclosure(m)
        k_lo, k_hi = log2_enclosure(k)
        return (m * (m_lo + Fraction(143, 10) * k_lo + CSTAR_LO),
                m * (m_hi + Fraction(143, 10) * k_hi + CSTAR_HI))

    checker.check('window CLOSED at m = 2.3e8: flat ceiling below '
                  'the 1.375e11 floor',
                  window_edge(230 * 10 ** 6, floor)[1] < floor)
    checker.check('window OPEN at m = 2.6e8: floor K = 1.375e11 '
                  'below the flat edge',
                  floor < window_edge(260 * 10 ** 6, floor)[0])
    ok = True
    for m in (100, 10 ** 4, 10 ** 6, 230 * 10 ** 6, 10 ** 12):
        lo, _ = window_edge(m, 2 * m)
        if not 2 * m < lo:
            ok = False
    checker.check('flat window contains K = 2m at every swept m '
                  '(the residual gap of part C never closes)', ok)

    return checker.finish()


if __name__ == '__main__':
    sys.exit(main())
