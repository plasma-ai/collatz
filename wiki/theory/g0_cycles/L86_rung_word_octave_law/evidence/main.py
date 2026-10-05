#!/usr/bin/env python3
"""Evidence for L86 (rung-word octave law).

What this checks
----------------
1. Certified ladder: continued-fraction terms of theta = log2(3)
   derived from the tools log2 enclosure (every floor decided by both
   endpoints agreeing), rungs (n, k) = (p_j + t p_{j+1},
   q_j + t q_{j+1}) for odd j; the sweep set is every ladder rung
   with 2 <= k <= 10^5 (35 rungs; --quick: k <= 2000, 12 rungs). At
   every swept rung the unimodular identity q_{j+1} n - p_{j+1} k = 1
   and gcd(n, k) = 1 (S2) are checked, and n equals n_min(k) decided
   from the enclosure.
2. Word and orbit: the rung word (characteristic Sturmian word of
   slope n/k, letters c_i = floor((i+1)n/k) - floor(i n/k) >= 1) has
   prefix sums sigma_i = floor(i n/k) and total n (S1); the map
   i -> i*n mod k is a bijection of {0, ..., k-1} (S2); the odd-orbit
   scan y_{i+1} = (3 y_i + D) / 2^{c_i} from y_0 = rho(s) produces a
   positive odd integer at every step and closes, y_k = y_0; y_0/D
   agrees with the exact rational fixed point of the word's affine
   map (tools realizer).
3. Exact element identity (S3): y_i 2^{sigma_i} = 3^i y_0 + D R_i,
   R_i = sum_{l<i} 3^{i-1-l} 2^{sigma_l}, at EVERY i for the rungs
   k in {3, 5, 17, 29, 971}, and on a stride-500 sample at k = 15601
   (full mode only); the closure instance R_k = rho(s) at those
   rungs.
4. Inequalities (ii), (iii), (iv) at every swept rung, each as a
   strict rational comparison against the SAFE side of a certified
   enclosure. Exact ingredients: 2^{+-delta} = (2^n / 3^k)^{+-1} and
   tau = D / 3^k are exact rationals in the rung integers;
   x_min = y_min/D, x_max = y_max/D, x_0 = y_0/D are exact.
   Enclosed ingredients: delta = n - k*theta from the theta
   enclosure; ln 2 by the series sum_{m >= 1} 1/(m 2^m) with tail
   bound 1/((M+1) 2^M); 2^{-1/k} = e^{-ln2/k} by the exponential
   series with certified alternating-tail bound. The minimum
   multiplicative slack over the sweep is reported per bound family.
5. Non-claim guard: the enclosure of k*delta(k) is strictly > 1 at
   k = 29 (both endpoints) and strictly < 1 at k = 3, 5, 17 --
   documenting why L86 makes no grid-ordering claim.
6. Observation reproduced (reported, not part of the theorem):
   y_min == y_0 -- the base rotation is the orbit minimum -- at
   every swept rung.

Convention guard: delta is the log2-unit margin; delta_nat =
delta * ln 2 is the natural-log margin. Both are printed for the
first rungs.

Exact integer/Fraction arithmetic; every enclosure is used on its
safe side only. Deterministic. Built on the shared ``tools`` harness
(Checker transcript, standard --quick flag).

Runtime: ~0.15 s --quick, ~5.5 s full (the k = 79335 orbit
dominates).
"""

import sys
from fractions import Fraction
from math import gcd

from tools import Checker, evidence_parser, log2_enclosure, word_affine

PREC = 256            # bits for the theta enclosure
K_CAP_FULL = 10**5    # sweep every ladder rung with 2 <= k <= cap
K_CAP_QUICK = 2000
IDENTITY_RUNGS = (3, 5, 17, 29, 971)  # S3 checked at every i
IDENTITY_SAMPLE = 15601             # S3 on a stride-500 sample (full)
SAMPLE_STRIDE = 500
LN2_TERMS = 100       # series terms for ln 2 (tail < 2^-100)
EXP_TERMS = 40        # series terms for e^x, 0 < x < 1


def scaled_enclosure(n, prec):
    """log2(n) as an integer enclosure [a, b] over 2^prec."""
    lo, hi = log2_enclosure(n, prec)
    return int(lo * (1 << prec)), -int(-hi * (1 << prec))


def cf_terms(a_int, b_int, prec, want):
    """Continued-fraction terms of theta from the integer enclosure
    [a_int, b_int] / 2^prec, each floor decided by both endpoints
    agreeing; returns fewer than ``want`` terms only if a floor is
    undecided (the caller checks the count)."""
    x_lo = Fraction(a_int, 1 << prec)
    x_hi = Fraction(b_int, 1 << prec)
    terms = []
    while len(terms) < want:
        f_lo = x_lo.numerator // x_lo.denominator
        f_hi = x_hi.numerator // x_hi.denominator
        if f_lo != f_hi:
            break
        terms.append(f_lo)
        r_lo, r_hi = x_lo - f_lo, x_hi - f_hi
        if r_lo == 0:
            break
        x_lo, x_hi = 1 / r_hi, 1 / r_lo
    return terms


def convergents(terms):
    """Convergents p_j/q_j of the CF, with p_0/q_0 = terms[0]/1."""
    ps, qs = [], []
    p2, p1, q2, q1 = 0, 1, 1, 0
    for a in terms:
        p2, p1 = p1, a * p1 + p2
        q2, q1 = q1, a * q1 + q2
        ps.append(p1)
        qs.append(q1)
    return ps, qs


def ln2_interval():
    """Certified enclosure of ln 2 = sum_{m>=1} 1/(m 2^m)."""
    partial = sum(Fraction(1, m << m) for m in range(1, LN2_TERMS + 1))
    tail = Fraction(1, (LN2_TERMS + 1) << LN2_TERMS)
    return partial, partial + tail


def exp_interval(x_lo, x_hi):
    """Certified enclosure of e^x for 0 <= x_lo <= x <= x_hi < 1,
    by the Taylor series with tail bound x^M/M! * 1/(1 - x)."""
    def partial(x):
        term, total = Fraction(1), Fraction(1)
        for m in range(1, EXP_TERMS):
            term *= Fraction(x, m)
            total += term
        return total, term  # term = x^(M-1)/(M-1)!
    lo, _ = partial(x_lo)
    hi, last = partial(x_hi)
    tail = last * Fraction(x_hi, EXP_TERMS - 1) / (1 - x_hi)
    return lo, hi + tail


def rung_word(n, k):
    """Letters c_i of the characteristic Sturmian word of slope n/k."""
    return [(i + 1) * n // k - i * n // k for i in range(k)]


def orbit_scan(n, k):
    """Exact odd-element scan of the rung-word cycle.

    Returns (D, y_0, y_min, y_max, closure_ok, parity_ok, letters);
    asserts nothing itself -- the caller checks.
    """
    letters = rung_word(n, k)
    word = []
    for c in letters:
        word.append(1)
        word.extend([0] * (c - 1))
    _, rho = word_affine(tuple(word))
    D = (1 << n) - 3**k
    y = y0 = rho
    y_min = y_max = y0
    parity_ok = y0 > 0 and y0 % 2 == 1
    for i, c in enumerate(letters):
        y = (3 * y + D) >> c
        if not (y > 0 and y % 2 == 1):
            parity_ok = False
        if i < k - 1:
            y_min = min(y_min, y)
            y_max = max(y_max, y)
    closure_ok = y == y0
    return D, y0, y_min, y_max, closure_ok, parity_ok, letters


def main():
    arguments = evidence_parser(
        'Verify L86: the exact log-grid structure, octave bounds, and '
        'absolute location of the rung-word rational cycle at every '
        'ladder rung k <= 10^5 (--quick: k <= 2000), as strict '
        'rational comparisons against certified enclosures.'
    ).parse_args()
    quick = arguments.quick
    k_cap = K_CAP_QUICK if quick else K_CAP_FULL
    checker = Checker()

    # -- certified theta enclosure and the ladder ---------------------
    theta_a, theta_b = scaled_enclosure(3, PREC)
    two_p = 1 << PREC
    checker.check('theta enclosure is a nontrivial interval of width'
                  f' <= 2^-{PREC - 1}',
                  0 < theta_a <= theta_b <= theta_a + 2)

    terms = cf_terms(theta_a, theta_b, PREC, 30)
    checker.check('>= 26 CF terms of theta decided from the enclosure',
                  len(terms) >= 26)
    ps, qs = convergents(terms)

    rungs = []  # (k, n, level j, t)
    for j in range(1, len(terms) - 2, 2):
        for t in range(terms[j + 2]):
            k = qs[j] + t * qs[j + 1]
            if k > k_cap:
                break
            if k >= 2:
                rungs.append((k, ps[j] + t * ps[j + 1], j, t))
    rungs.sort()
    checker.check(f'sweep set: {len(rungs)} ladder rungs with '
                  f'2 <= k <= {k_cap}',
                  len(rungs) == (12 if quick else 35))

    def n_min(k):
        f_lo = k * theta_a // two_p
        f_hi = k * theta_b // two_p
        return f_lo + 1 if f_lo == f_hi else None

    checker.check('every swept rung has n = n_min(k) (enclosure-'
                  'decided), unimodular certificate '
                  'q_{j+1} n - p_{j+1} k = 1, and gcd(n, k) = 1',
                  all(n == n_min(k)
                      and qs[j + 1] * n - ps[j + 1] * k == 1
                      and gcd(n, k) == 1
                      for k, n, j, _ in rungs))

    # -- certified scalar enclosures ----------------------------------
    ln2_lo, ln2_hi = ln2_interval()
    checker.check('ln 2 series enclosure brackets 0.6931 < ln 2 < '
                  '0.6932',
                  Fraction(6931, 10**4) < ln2_lo <= ln2_hi
                  < Fraction(6932, 10**4))

    def delta_iv(k, n):
        return (n - Fraction(k * theta_b, two_p),
                n - Fraction(k * theta_a, two_p))

    def inv_two_1k_iv(k):
        """Certified enclosure of 2^{-1/k} = 1 / e^{ln2 / k}."""
        e_lo, e_hi = exp_interval(ln2_lo / k, ln2_hi / k)
        return 1 / e_hi, 1 / e_lo

    # -- sweep: word/orbit structure and the inequalities -------------
    slack = {}  # bound family -> min multiplicative slack (float)

    def note(family, attained, bound):
        s = float(Fraction(attained) / Fraction(bound))
        if family not in slack or s < slack[family]:
            slack[family] = s

    structure_ok = True
    bounds_ok = True
    observation_ok = True
    convention_lines = []
    identity_data = {}
    for k, n, j, t in rungs:
        D, y0, y_min, y_max, closed, odd_ok, letters = orbit_scan(n, k)
        # word structure (S1) and the m_i bijection (S2)
        sigma, sigma_ok = 0, True
        for i, c in enumerate(letters):
            if sigma != i * n // k:
                sigma_ok = False
            sigma += c
        sigma_ok = sigma_ok and sigma == n
        bij_ok = len({i * n % k for i in range(k)}) == k
        if not (sigma_ok and bij_ok and closed and odd_ok
                and min(letters) >= 1):
            structure_ok = False
        if y_min != y0:
            observation_ok = False
        if k in IDENTITY_RUNGS or k == IDENTITY_SAMPLE:
            identity_data[k] = (n, D, y0)

        # exact rational ingredients
        pow3, pow2 = 3**k, 1 << n
        two_delta = Fraction(pow2, pow3)          # 2^delta, exact
        inv_two_delta = 1 / two_delta             # 2^-delta, exact
        tau = Fraction(D, pow3)                   # 2^delta - 1, exact
        x_0 = Fraction(y0, D)
        x_min = Fraction(y_min, D)
        x_max = Fraction(y_max, D)
        d_lo, d_hi = delta_iv(k, n)
        it_lo, it_hi = inv_two_1k_iv(k)           # 2^{-1/k}

        if len(convention_lines) < 4:
            convention_lines.append(
                f'  k={k}: delta={float(d_lo):.6f} (log2 units), '
                f'delta_nat={float(d_lo * ln2_lo):.6f}, '
                f'tau={float(tau):.6f}')

        # Safe sides: a theorem lower bound is checked against the
        # UPPER end of its enclosure, an upper bound against the
        # LOWER end -- every passing comparison is strictly stronger
        # than the claimed inequality.
        # (ii) relative spread -- 2^{(k-1)/k} = 2 * 2^{-1/k}
        ok = x_0 * inv_two_delta <= x_min <= x_0
        note('(ii) x_min in [x_0 2^-d, x_0]',
             x_min, x_0 * inv_two_delta)
        lo_ii = x_0 * 2 * it_hi * inv_two_delta
        hi_ii = x_0 * 2 * it_lo * two_delta
        ok &= lo_ii <= x_max <= hi_ii
        note('(ii) x_max lower', x_max, lo_ii)
        note('(ii) x_max upper', hi_ii, x_max)
        # ratio: 2^{1 - 1/k - delta} <= x_max/x_min <= 2^{1-1/k+2d}
        ok &= (2 * it_hi * inv_two_delta
               <= x_max / x_min
               <= 2 * it_lo * two_delta**2)
        # (iii) absolute location; x*/(2 ln2) = k / (6 delta ln2^2)
        ok &= tau < 2
        loc_lo = (Fraction(k, 6) / (d_lo * ln2_lo**2)
                  * inv_two_delta * (1 - tau / 2))
        loc_hi = (Fraction(k, 6) / (d_hi * ln2_hi**2)
                  * two_delta / (1 - ln2_lo / (2 * k)))
        ok &= loc_lo <= x_0 <= loc_hi
        note('(iii) x_0 lower', x_0, loc_lo)
        note('(iii) x_0 upper', loc_hi, x_0)
        # (iv) octave bounds against the flat ideal
        iv1 = (Fraction(k, 6) / (d_lo * ln2_lo**2)
               * inv_two_delta**2 * (1 - tau / 2))
        iv2 = (Fraction(k, 6) / (d_hi * ln2_hi**2)
               * two_delta / (1 - ln2_lo / (2 * k)))
        iv3 = (Fraction(k, 3) / (d_hi * ln2_hi**2)
               * two_delta**2 * it_lo / (1 - ln2_lo / (2 * k)))
        iv4 = (Fraction(k, 3) / (d_lo * ln2_lo**2)
               * inv_two_delta**2 * it_hi * (1 - tau / 2))
        ok &= iv1 <= x_min <= iv2 and iv4 <= x_max <= iv3
        note('(iv) x_min lower', x_min, iv1)
        note('(iv) x_min upper', iv2, x_min)
        note('(iv) x_max upper', iv3, x_max)
        note('(iv) x_max lower', x_max, iv4)
        if not ok:
            bounds_ok = False

    checker.check('word/orbit structure at every swept rung: prefix '
                  'sums are floors, letters >= 1, m_i bijection, '
                  'stepwise odd positivity, closure y_k = y_0',
                  structure_ok)
    checker.check('inequalities (ii), (iii), (iv) hold at every swept '
                  'rung, each on the safe side of its enclosure',
                  bounds_ok)
    min_family = min(slack, key=lambda f: slack[f])
    checker.check('positive multiplicative slack in every bound '
                  f'family; tightest: {min_family} at '
                  f'{slack[min_family]:.6f}',
                  all(s >= 1 for s in slack.values()))
    checker.check('observation reproduced (not a theorem claim): '
                  'y_min = y_0 at every swept rung',
                  observation_ok)

    # -- S3 identity at selected rungs --------------------------------
    identity_ok = True
    closure_rho_ok = True
    for k in IDENTITY_RUNGS + ((IDENTITY_SAMPLE,) if not quick else ()):
        if k not in identity_data:
            identity_ok = False
            continue
        n, D, y0 = identity_data[k]
        letters = rung_word(n, k)
        stride = SAMPLE_STRIDE if k == IDENTITY_SAMPLE else 1
        y, R, sigma = y0, 0, 0
        for i, c in enumerate(letters):
            R = 3 * R + (1 << sigma)
            sigma += c
            y = (3 * y + D) >> c
            if (i + 1) % stride == 0 or i == k - 1:
                if y << sigma != 3**(i + 1) * y0 + D * R:
                    identity_ok = False
        # closure instance R_k = rho(s): y_k = y_0 and sigma_k = n
        if not (y == y0 and sigma == n and R == y0):
            closure_rho_ok = False
    sampled = ('' if quick
               else f', stride-{SAMPLE_STRIDE} at k = {IDENTITY_SAMPLE}')
    checker.check('S3 exact element identity y_i 2^sigma_i = 3^i y_0 '
                  f'+ D R_i at every i for k in {IDENTITY_RUNGS}'
                  + sampled,
                  identity_ok)
    checker.check('closure instance: sigma_k = n and R_k = rho(s) = '
                  'y_0 at the identity rungs',
                  closure_rho_ok)

    # -- non-claim guard ----------------------------------------------
    def k_delta_iv(k, n):
        lo, hi = delta_iv(k, n)
        return k * lo, k * hi

    guard = {k: k_delta_iv(k, n) for k, n, _, _ in rungs
             if k in (3, 5, 17, 29)}
    checker.check('non-claim guard: k*delta < 1 certified at '
                  'k = 3, 5, 17 (both endpoints)',
                  all(guard[k][1] < 1 for k in (3, 5, 17)))
    checker.check('non-claim guard: k*delta > 1 certified at k = 29 '
                  f'(both endpoints; value {float(guard[29][0]):.8f})',
                  guard[29][0] > 1)

    print('convention guard (delta in log2 units, delta_nat = '
          'delta ln 2):')
    for line in convention_lines:
        print(line)

    return checker.finish()


if __name__ == '__main__':
    sys.exit(main())
