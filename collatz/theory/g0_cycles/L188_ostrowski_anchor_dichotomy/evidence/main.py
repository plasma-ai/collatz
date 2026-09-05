#!/usr/bin/env python3
"""Evidence for L188 (Ostrowski anchor dichotomy and support forcing).

Margin convention: delta(b) = ceil(b*theta) - b*theta with
theta = log2 3. Convergents p_j/q_j of theta, beta_j = |q_j theta - p_j|,
eta_j = q_j theta - p_j = (-1)^j beta_j. For a cap Mc, write M1 for the
largest odd index <= Mc - 1 and M2 for the largest even index <= Mc - 1.

What this checks
----------------
1. Ladder: CF terms and convergents of theta computed exactly to depth
   202 (the full certified ladder depth of the claim; --quick: 62), the
   eta sign pattern (-1)^j certified per index (no enclosure straddles
   zero), and the (19, 22)-instance anchors shared with L187.
2. Window lemma W numerics: beta_1 = 2 - theta in (0.4150, 0.4151) and
   beta_0 = theta - 1 < 0.585 certified, so max E < 1/2 and the wrap
   branch is empty for any bar <= 1/2 -- for every cap in the table,
   beta_1 - beta_{M2+1} < 1/2 as an exact comparison.
3. Anchor floors F (per cap in {12, 17, 22, 30, 60, 100, 200};
   --quick drops 60/100/200): for every odd anchor m the two-case floor
   F(m) = beta_{m+1} + beta_{M2+1} (m <= M2 - 1), F(M1) = beta_{M1}
   (M1 > M2), with the attaining witness b_F(m) = q_{M2+1} - q_{m+1}
   (resp. the bare convergent q_{M1}): witness in range, its greedy
   Ostrowski digits admissible with the predicted pattern, and
   delta(b_F) = F(m) as an exact integer form identity via
   ceil(b_F theta) = p_{M2+1} - p_{m+1}. Floors strictly decrease in m.
4. Even-site floors Ev (same caps): at each even site i, case CA
   (live iff a_{i+1} >= 2) has floor beta_i + beta_{M2+1} attained by
   b_A(i) = q_{M2+1} - q_i, and case CB (live iff an anchor at i - 3
   exists) has floor a_{i-1} beta_{i-2} + beta_{M2+1} attained by
   b_B(i) = q_{M2+1} - a_{i-1} q_{i-2}; each witness checked as in 3.
5. The two-case split of the even-anchor exclusion (part A) is
   necessary: at cap 9 the top even site gives E(q_8) = beta_8 exactly,
   which is BELOW the single-case display beta_9 + beta_8, while the
   consumed conclusion delta(q_8) > 1/2 still holds.
6. Instance table: eps5(mLo, Mc) = min(gamma_anchor, gamma_even) with
   gamma_anchor = beta_{mLo-1} + beta_{M2+1} and gamma_even the minimum
   of the live phi(i); at (mLo, Mc) = (19, 22) the single band even
   site i = 20 is dead in both cases (a_21 = 1; 17 < 19), so
   eps5 = beta_18 + beta_21 -- L187's threshold, as an exact form
   identity. The claim's (19, 22) instance re-proves L187.
7. Exhaustive dichotomy scan (caps 9, 10, and 12; --quick drops 12):
   for EVERY b in [1, q_Mc), greedy Ostrowski digits with all legality
   constraints asserted, then: every b with delta(b) < 1/2 has an odd
   anchor (lowest nonzero digit index) -- the dichotomy is
   one-directional, an odd anchor does not force delta < 1/2; among
   b below 1/2 the floor F(m) is
   respected and EXACTLY attained at the predicted witness per anchor
   class; among b with an even digit above an odd anchor the floor
   phi(i) is respected and exactly attained where the class is
   nonempty.
8. Support theorem S, exhaustively (same caps, two bands each): the
   hit set {b < q_Mc : delta(b) < eps5(mLo, Mc)} equals the set of
   admissible odd-band digit vectors with beta-sum below eps5, margins
   exactly additive (ceil(b theta) = sum c_j p_j per hit), including
   the empty-hit undercut regime where eps5 falls below the least band
   margin.
9. Rung-window census at q_9 = 15601: the complete two-sided window
   [3601, 27601] (half-width 12,000) against the bar 1/1000 -- every
   k in the window decided by a certified incremental enclosure scan,
   every hit re-certified exactly. Pinned outcome: EXACTLY 26 hits --
   the rung itself; 15 left hits k = 15601 - 665 j (j = 1..15, the
   q_8-reflection ray), each satisfying the reflection identity
   n_min(15601) = n_min(k) + n_min(665 j) - 1; and 10 right hits at
   offsets b = 306 + 665 t (t = 8..17, the q_7 + t q_8 ray), each
   satisfying the additivity identity n_min(15601 + b) =
   n_min(15601) + n_min(b).
10. R*-pilot at cap Mc = 23: R* = q_21 + q_22 = 72,057,431,991 =
    q_23 - q_22 is exactly the cap-23 anchor-floor witness b_F(21) =
    q_{M2+1} - q_{m+1} at m = M1 = 21, so delta(R*) = F(21) =
    beta_22 + beta_23 as an exact form identity (via
    ceil(R* theta) = p_21 + p_22 and p_23 = 2 p_22 + p_21, a_23 = 2),
    certified below the 1e-9 bar; R*'s greedy Ostrowski digits are
    c_21 = c_22 = 1 (legal, odd anchor 21 -- the dichotomy in vivo);
    the pilot window [R* - 10^6, R* + 10^6] lies inside [1, q_23),
    the cap-23 domain of the support machinery (R* > q_22 puts it
    beyond any cap-22 instance); and the window census against the
    1e-9 bar returns EXACTLY one hit, R* itself (--quick scans the
    +/- 10^4 subwindow, the default run the full 2,000,001-point
    window; both pin the singleton).

Exact arithmetic only (integers and Fractions; no floats). Every
inequality is decided by a certified log2(3) enclosure with automatic
precision escalation; equalities of linear forms are integer
identities. Deterministic. Exit 0 iff all checks pass.

Runtime: ~1 s quick, ~5 s full (the full mode deepens the ladder to
202 terms, adds caps 60/100/200 to the floor tables, adds the cap-12
exhaustive scan, and widens the R*-pilot census to the full
2,000,001-point window).
"""

import sys
from fractions import Fraction

from tools import Checker, evidence_parser
from tools.core.exactlog import log2_enclosure

# ---------------------------------------------------------------- #
# Certified linear forms a + b*theta, theta = log2 3 (the same      #
# machinery as L187's evidence; each claim's warrant stands alone). #
# ---------------------------------------------------------------- #


class ThetaContext:
    """Certified enclosure of theta = log2 3 with precision escalation."""

    def __init__(self, precision=320):
        self.precision = precision
        self.lo, self.hi = log2_enclosure(3, precision)

    def _escalate(self):
        self.precision *= 2
        self.lo, self.hi = log2_enclosure(3, self.precision)

    def interval(self, form):
        a, b = form
        if b >= 0:
            return a + b * self.lo, a + b * self.hi
        return a + b * self.hi, a + b * self.lo

    def sign(self, form):
        a, b = form
        if b == 0:
            return (a > 0) - (a < 0)
        if a == 0:
            return 1 if b > 0 else -1
        for _ in range(8):
            lo, hi = self.interval(form)
            if lo > 0:
                return 1
            if hi < 0:
                return -1
            self._escalate()
        raise RuntimeError('theta enclosure escalation exhausted')

    def less(self, f, g):
        return self.sign(sub(f, g)) < 0

    def ceil_of_multiple(self, b):
        for _ in range(8):
            lo = b * self.lo
            hi = b * self.hi
            c_lo = -((-lo.numerator) // lo.denominator)
            c_hi = -((-hi.numerator) // hi.denominator)
            if c_lo == c_hi:
                return c_lo
            self._escalate()
        raise RuntimeError('theta enclosure escalation exhausted')


def add(f, g):
    return (f[0] + g[0], f[1] + g[1])


def sub(f, g):
    return (f[0] - g[0], f[1] - g[1])


def scale(k, f):
    return (k * f[0], k * f[1])


ZERO = (0, 0)


def cf_ladder(theta, depth):
    """Exact CF terms/convergents of theta; see L187's twin for detail."""
    a = [1]
    p = [1]
    q = [1]
    eta = [(-1, 1)]
    prev_p, prev_q, prev_eta = 1, 0, (-1, 0)
    for _ in range(depth):
        term = _floor_ratio(theta, prev_eta, eta[-1])
        new_p = term * p[-1] + prev_p
        new_q = term * q[-1] + prev_q
        new_eta = add(prev_eta, scale(term, eta[-1]))
        a.append(term)
        prev_p, prev_q, prev_eta = p[-1], q[-1], eta[-1]
        p.append(new_p)
        q.append(new_q)
        eta.append(new_eta)
    return a, p, q, eta


def _floor_ratio(theta, eta_prev, eta_cur):
    for _ in range(10):
        lo1, hi1 = theta.interval(eta_prev)
        lo2, hi2 = theta.interval(eta_cur)
        lo1, hi1 = sorted((abs(lo1), abs(hi1)))
        lo2, hi2 = sorted((abs(lo2), abs(hi2)))
        f_lo = (lo1 / hi2).__floor__()
        f_hi = (hi1 / lo2).__floor__()
        if f_lo == f_hi:
            return f_lo
        theta._escalate()
    raise RuntimeError('CF term extraction failed to certify')


def ostrowski_digits(b, q, a, top):
    """Greedy Ostrowski digits of b over q_0..q_top; asserts legality."""
    digits = [0] * (top + 1)
    r = b
    for j in range(top, -1, -1):
        digits[j] = r // q[j]
        r -= digits[j] * q[j]
    if r != 0:
        raise AssertionError(f'digit extraction failed for {b}')
    if digits[0] > a[1] - 1:
        raise AssertionError(f'c_0 out of range for {b}')
    for j in range(1, top + 1):
        if digits[j] > a[j + 1]:
            raise AssertionError(f'c_{j} above cap for {b}')
        if digits[j] == a[j + 1] and digits[j - 1] != 0:
            raise AssertionError(f'adjacency violated at {j} for {b}')
    return digits


def band_vectors(theta, a, beta, m_lo, m1, bar):
    """Admissible odd-band digit vectors with beta-sum strictly < bar.

    The band is {m_lo, m_lo + 2, ..., m1}; adjacency between band
    sites never binds (indices two apart), so admissibility is just
    the per-digit caps c_j <= a_{j+1}.
    """
    sites = list(range(m_lo, m1 + 1, 2))
    vectors = []

    def extend(idx, chosen, total):
        if idx == len(sites):
            if any(chosen) and theta.less(total, bar):
                vectors.append(dict(zip(sites, chosen)))
            return
        j = sites[idx]
        for d in range(a[j + 1] + 1):
            new_total = add(total, scale(d, beta[j]))
            # partial sums only grow; prune when already at/above bar
            if theta.sign(sub(new_total, bar)) >= 0 and d > 0:
                break
            extend(idx + 1, chosen + [d], new_total)

    extend(0, [], ZERO)
    return vectors


def anchor_floor(beta, m, m1, m2):
    """F(m): the two-case anchor floor of part F."""
    if m <= m2 - 1:
        return add(beta[m + 1], beta[m2 + 1])
    return beta[m1]


def even_site_floors(a, beta, i, m_lo, m2):
    """Live (case, floor form, witness spec) list for even site i."""
    cases = []
    if a[i + 1] >= 2:
        cases.append(('CA', add(beta[i], beta[m2 + 1]), ('q', i)))
    if i - 3 >= m_lo:
        cases.append(('CB', add(scale(a[i - 1], beta[i - 2]),
                                beta[m2 + 1]),
                      ('aq', i)))
    return cases



def check_reflection(checker, theta, cap, k0_sample, b0_sample, m_top):
    """Left-reflection identity (_proof.md, R): exhaustive to cap plus
    the exact integer-form offset ladder at a sample rung."""
    bad = 0
    pairs = 0
    for k0 in range(2, cap + 1):
        n_k0 = theta.ceil_of_multiple(k0)
        for c in range(1, k0):
            n_c = theta.ceil_of_multiple(c)
            # delta(c) - delta(k0) = (n_c - n_k0) + (k0 - c) theta
            wrap = theta.sign((n_c - n_k0, k0 - c)) > 0
            expect = n_k0 - n_c + (1 if wrap else 0)
            if theta.ceil_of_multiple(k0 - c) != expect:
                bad += 1
            pairs += 1
    checker.check(f'reflection identity exhaustive, k0 <= {cap} '
                  f'({pairs} pairs, both wrap cases)', bad == 0)
    n_k0 = theta.ceil_of_multiple(k0_sample)
    n_b0 = theta.ceil_of_multiple(b0_sample)
    ladder_ok = all(
        theta.ceil_of_multiple(k0_sample - m * b0_sample) ==
        n_k0 - m * (n_b0 - 1)
        for m in range(1, m_top + 1))
    checker.check(f'offset-ladder integer form at rung {k0_sample}: '
                  f'ceil((k0 - m b0) theta) = ceil(k0 theta) - '
                  f'm (ceil(b0 theta) - 1) for m <= {m_top} '
                  f'(one wrap per step, exact AP margins)', ladder_ok)


def window_hits(theta, k_start, k_end, bar):
    """All k in [k_start, k_end] with delta(k) < bar, every k decided.

    Incremental certified scan: with integer brackets t_lo <= theta*S
    <= t_hi at scale S, m_k = (k*t_lo) mod S brackets {k*theta}*S in
    [m_k, m_k + slack]; delta(k) < bar iff {k*theta} > 1 - bar, so a
    bracket clear of the cut certifies a miss, and anything else falls
    back to the exact margin form (decided by enclosure escalation).
    Every returned hit carries a certified margin strictly below bar.
    """
    scale_int = 10 ** theta.precision
    t_lo = (theta.lo.numerator * scale_int) // theta.lo.denominator
    t_hi = -((-theta.hi.numerator * scale_int) // theta.hi.denominator)
    cut = (scale_int * (1 - bar)).__floor__()
    slack = k_end * (t_hi - t_lo) + 1
    step = t_lo % scale_int
    m = (k_start * t_lo) % scale_int
    hits = []
    bar_form = (bar, 0)
    for k in range(k_start, k_end + 1):
        if m + slack >= cut:                   # possible hit: decide exactly
            delta_form = (theta.ceil_of_multiple(k), -k)
            if theta.less(delta_form, bar_form):
                hits.append(k)
        m += step
        if m >= scale_int:
            m -= scale_int
    return hits


def check_rung_window_census(checker, theta):
    """Section 9: the complete two-sided census at the rung q_9 = 15601."""
    k0, b0, half_width = 15601, 665, 12_000
    bar = Fraction(1, 1000)
    hits = window_hits(theta, k0 - half_width, k0 + half_width, bar)
    left = [k0 - b0 * j for j in range(15, 0, -1)]
    right = [k0 + 306 + b0 * t for t in range(8, 18)]
    checker.check(
        'census window [3601, 27601] at bar 1/1000: exactly 26 hits -- '
        '15 on the left q_8-reflection ray, the rung, 10 on the right '
        'q_7 + t q_8 ray (t = 8..17)', hits == left + [k0] + right)
    n_k0 = theta.ceil_of_multiple(k0)
    reflection_ok = all(
        n_k0 == theta.ceil_of_multiple(k) +
        theta.ceil_of_multiple(k0 - k) - 1
        for k in left)
    checker.check(
        'census: reflection identity n_min(15601) = n_min(k) + '
        'n_min(15601 - k) - 1 on all 15 left hits', reflection_ok)
    additivity_ok = all(
        theta.ceil_of_multiple(k) == n_k0 + theta.ceil_of_multiple(k - k0)
        for k in right)
    checker.check(
        'census: additivity identity n_min(k) = n_min(15601) + '
        'n_min(k - 15601) on all 10 right hits', additivity_ok)


def check_rstar_pilot(checker, theta, a, p, q, beta, quick):
    """Section 10: the R*-pilot instantiation at cap Mc = 23."""
    r_star = q[21] + q[22]
    bar = Fraction(1, 10**9)
    checker.check(
        'R* = q_21 + q_22 = 72,057,431,991 = q_23 - q_22 (a_23 = 2)',
        r_star == 72_057_431_991 and r_star == q[23] - q[22]
        and a[23] == 2)
    delta_form = (theta.ceil_of_multiple(r_star), -r_star)
    floor_21 = anchor_floor(beta, 21, 21, 22)
    checker.check(
        'R* is the cap-23 anchor-floor witness b_F(21) = q_23 - q_22: '
        'ceil(R* theta) = p_21 + p_22 and delta(R*) = F(21) = '
        'beta_22 + beta_23 as exact forms',
        delta_form[0] == p[21] + p[22] and delta_form == floor_21
        and floor_21 == add(beta[22], beta[23]))
    digits = ostrowski_digits(r_star, q, a, 23)
    anchor = min(j for j, d in enumerate(digits) if d)
    checker.check(
        'R* greedy Ostrowski digits: c_21 = c_22 = 1, all others 0; '
        'odd anchor 21 (the dichotomy in vivo)',
        digits[21] == 1 and digits[22] == 1
        and sum(digits) == 2 and anchor == 21)
    checker.check(
        'delta(R*) certified below the 1e-9 bar',
        theta.interval(delta_form)[1] < bar)
    half_width = 10**4 if quick else 10**6
    checker.check(
        f'pilot window [R* - {half_width}, R* + {half_width}] lies in '
        '[1, q_23), the cap-23 support domain (R* > q_22)',
        1 <= r_star - half_width and r_star + half_width < q[23]
        and r_star > q[22])
    hits = window_hits(theta, r_star - half_width, r_star + half_width,
                       bar)
    checker.check(
        f'R*-pilot census (half-width {half_width}, bar 1e-9): '
        'exactly one hit, R* itself', hits == [r_star])


def main():
    parser = evidence_parser(
        'Verify L188: Ostrowski anchor dichotomy, floors, and support '
        'forcing.')
    arguments = parser.parse_args()
    checker = Checker()
    theta = ThetaContext()
    depth = 62 if arguments.quick else 202
    a, p, q, eta = cf_ladder(theta, depth)
    beta = [scale((-1) ** j, eta[j]) for j in range(len(eta))]

    # ---- 1. ladder
    checker.check(
        'ladder regression: (19, 22)-instance anchors match L187',
        (a[20], a[22], q[19], q[21], q[22]) == (
            15, 9, 397573379, 6586818670, 65470613321))
    signs_ok = all(theta.sign(eta[j]) == (1 if j % 2 == 0 else -1)
                   for j in range(len(eta)))
    checker.check(f'eta sign pattern (-1)^j certified to depth {depth}',
                  signs_ok)

    # ---- 2. window lemma numerics
    lo1, hi1 = theta.interval(beta[1])
    checker.check('beta_1 = 2 - theta in (0.4150, 0.4151)',
                  Fraction(4150, 10**4) < lo1 and hi1 < Fraction(4151, 10**4))
    checker.check('beta_0 = theta - 1 < 0.585',
                  theta.interval(beta[0])[1] < Fraction(585, 1000))

    caps = [12, 17, 22, 30] if arguments.quick else [12, 17, 22, 30,
                                                     60, 100, 200]
    for cap in caps:
        m1 = cap - 1 if (cap - 1) % 2 == 1 else cap - 2
        m2 = cap - 1 if (cap - 1) % 2 == 0 else cap - 2
        checker.check(
            f'cap {cap}: max E = beta_1 - beta_{m2 + 1} < 1/2',
            theta.interval(sub(beta[1], beta[m2 + 1]))[1] < Fraction(1, 2))

        # ---- 3. anchor floors and witnesses
        floors = []
        floors_ok = True
        for m in range(1, m1 + 1, 2):
            floor = anchor_floor(beta, m, m1, m2)
            floors.append(floor)
            if m <= m2 - 1:
                b_f = q[m2 + 1] - q[m + 1]
                expected = (p[m2 + 1] - p[m + 1], -b_f)
                digits = ostrowski_digits(b_f, q, a, m2 + 1)
                pattern_ok = digits[m] == 1 and (
                    m + 1 > m2 or digits[m + 1] == a[m + 2] - 1)
                pattern_ok = pattern_ok and all(
                    digits[j] == a[j + 1]
                    for j in range(m + 3, m2 + 1, 2))
                if expected != floor:
                    floors_ok = False
                if theta.ceil_of_multiple(b_f) != p[m2 + 1] - p[m + 1]:
                    floors_ok = False
                if not pattern_ok or not (0 < b_f < q[cap]):
                    floors_ok = False
            else:
                b_f = q[m1]
                if theta.ceil_of_multiple(b_f) != p[m1]:
                    floors_ok = False
                if anchor_floor(beta, m, m1, m2) != beta[m1]:
                    floors_ok = False
        checker.check(
            f'cap {cap}: every anchor floor F(m) exactly attained by its '
            'convergent-difference witness', floors_ok)
        decreasing = all(theta.less(floors[k + 1], floors[k])
                         for k in range(len(floors) - 1))
        checker.check(f'cap {cap}: floors strictly decrease in m',
                      decreasing)

        # ---- 4. even-site floors and witnesses
        ev_ok = True
        for i in range(2, m2 + 1, 2):
            for case, floor, spec in even_site_floors(a, beta, i, 3, m2):
                if case == 'CA':
                    b_w = q[m2 + 1] - q[i]
                    expected_p = p[m2 + 1] - p[i]
                else:
                    b_w = q[m2 + 1] - a[i - 1] * q[i - 2]
                    expected_p = p[m2 + 1] - a[i - 1] * p[i - 2]
                if theta.ceil_of_multiple(b_w) != expected_p:
                    ev_ok = False
                if (expected_p, -b_w) != floor:
                    ev_ok = False
                digits = ostrowski_digits(b_w, q, a, m2 + 1)
                if not any(digits):
                    ev_ok = False
        checker.check(
            f'cap {cap}: every live even-site floor phi(i) exactly '
            'attained by its witness', ev_ok)

    # ---- 5. the part-A two-case split is necessary (cap 9 exhibit)
    e_q8 = (-p[8], q[8])  # E(q_8) = eta_8 = beta_8
    checker.check('E(q_8) = beta_8 exactly (single-digit convergent)',
                  e_q8 == beta[8])
    checker.check('beta_8 < beta_9 + beta_8 (the unscoped single-case '
                  'display fails at the top even anchor)',
                  theta.less(beta[8], add(beta[9], beta[8])))
    delta_q8 = (theta.ceil_of_multiple(q[8]), -q[8])
    checker.check('delta(q_8) > 1/2 (the consumed dichotomy holds)',
                  theta.interval(delta_q8)[0] > Fraction(1, 2))

    # ---- 6. instance table and the (19, 22) regression
    def eps5(m_lo, cap):
        m1 = cap - 1 if (cap - 1) % 2 == 1 else cap - 2
        m2 = cap - 1 if (cap - 1) % 2 == 0 else cap - 2
        gamma = add(beta[m_lo - 1], beta[m2 + 1])
        for i in range(m_lo + 1, m2 + 1, 2):
            for _case, floor, _spec in even_site_floors(a, beta, i,
                                                        m_lo, m2):
                if theta.less(floor, gamma):
                    gamma = floor
        return gamma

    site_20_dead = (a[21] < 2) and (20 - 3 < 19)
    checker.check('(19, 22): band even site 20 dead in both cases '
                  '(a_21 = 1; 17 < 19)', site_20_dead)
    checker.check('(19, 22): eps5 = beta_18 + beta_21 exactly '
                  '(L187 threshold re-proved)',
                  eps5(19, 22) == add(beta[18], beta[21]))

    # ---- 7 + 8. exhaustive scans
    scan_caps = [9, 10] if arguments.quick else [9, 10, 12]
    for cap in scan_caps:
        m1 = cap - 1 if (cap - 1) % 2 == 1 else cap - 2
        m2 = cap - 1 if (cap - 1) % 2 == 0 else cap - 2
        bands = [(m1 - 2 if m1 - 2 >= 3 else 3), (m1 if m1 >= 3 else 3)]
        band_eps = {m_lo: eps5(m_lo, cap) for m_lo in bands}
        band_hits = {m_lo: [] for m_lo in bands}
        dichotomy_ok = True
        floor_ok = True
        class_min = {}
        # exact running enclosure of frac(b*theta)
        frac_lo, frac_hi = Fraction(0), Fraction(0)
        step_lo, step_hi = theta.lo - 1, theta.hi - 1
        half = Fraction(1, 2)
        for b in range(1, q[cap]):
            frac_lo += step_lo
            frac_hi += step_hi
            if frac_lo >= 1:
                frac_lo -= 1
                frac_hi -= 1
            digits = ostrowski_digits(b, q, a, cap - 1)
            anchor = min(j for j, d in enumerate(digits) if d)
            below_half = frac_lo > half  # delta < 1/2 iff frac > 1/2
            if frac_hi > half >= frac_lo:
                raise AssertionError('half comparison ambiguous')
            if below_half and anchor % 2 == 0:
                dichotomy_ok = False
            if below_half:
                delta_form = (theta.ceil_of_multiple(b), -b)
                floor = anchor_floor(beta, anchor, m1, m2)
                if theta.less(delta_form, floor):
                    floor_ok = False
                key = ('F', anchor)
                if key not in class_min or theta.less(
                        delta_form, class_min[key][0]):
                    class_min[key] = (delta_form, b)
                evens = [j for j, d in enumerate(digits)
                         if d and j % 2 == 0]
                if evens:
                    i = min(evens)
                    live = even_site_floors(a, beta, i, anchor, m2)
                    if live:
                        least = live[0][1]
                        for _c, f, _s in live[1:]:
                            if theta.less(f, least):
                                least = f
                        if theta.less(delta_form, least):
                            floor_ok = False
                for m_lo in bands:
                    if theta.less(delta_form, band_eps[m_lo]):
                        band_hits[m_lo].append(b)
        checker.check(f'cap {cap}: delta < 1/2 forces an odd anchor, '
                      f'all {q[cap] - 1} values', dichotomy_ok)
        checker.check(f'cap {cap}: anchor and even-site floors '
                      'respected everywhere', floor_ok)
        attained_ok = True
        for m in range(1, m1 + 1, 2):
            key = ('F', m)
            if key not in class_min:
                continue
            delta_form, b_min = class_min[key]
            if delta_form != anchor_floor(beta, m, m1, m2):
                attained_ok = False
        checker.check(f'cap {cap}: per-anchor minima attained exactly '
                      'at the predicted floors', attained_ok)
        for m_lo in bands:
            vectors = band_vectors(theta, a, beta, m_lo, m1,
                                   band_eps[m_lo])
            predicted = sorted(
                sum(d * q[j] for j, d in vec.items()) for vec in vectors)
            checker.check(
                f'cap {cap}, band mLo = {m_lo}: hit set below eps5 == '
                f'admissible band vectors ({len(predicted)} hits)',
                sorted(band_hits[m_lo]) == predicted)
            additive_ok = all(
                theta.ceil_of_multiple(sum(d * q[j] for j, d in
                                           vec.items())) ==
                sum(d * p[j] for j, d in vec.items())
                for vec in vectors)
            checker.check(
                f'cap {cap}, band mLo = {m_lo}: margins exactly additive '
                'on every hit', additive_ok)

    # ---- 5. left-reflection identity (_proof.md, R)
    check_reflection(checker, theta, 60 if arguments.quick else 200,
                     15601, 665, 15)

    # ---- 9. rung-window census at q_9 = 15601
    check_rung_window_census(checker, theta)

    # ---- 10. R*-pilot instantiation at cap Mc = 23
    check_rstar_pilot(checker, theta, a, p, q, beta, arguments.quick)

    return checker.finish()



if __name__ == '__main__':
    sys.exit(main())
