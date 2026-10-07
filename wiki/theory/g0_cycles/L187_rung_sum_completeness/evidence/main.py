#!/usr/bin/env python3
"""Evidence for L187 (rung-sum completeness at the (19, 22) instance).

Margin convention: delta(b) = ceil(b*theta) - b*theta with
theta = log2 3. Convergents p_j/q_j of theta, beta_j = |q_j theta - p_j|,
eta_j = q_j theta - p_j = (-1)^j beta_j, eps* = beta_18 + beta_21.

What this checks
----------------
1. Ladder regression: the continued-fraction terms a_1..a_23 of theta
   computed exactly (certified enclosure arithmetic; every comparison
   an integer power comparison at heart), the tail
   (a_19, ..., a_24) = (1, 15, 1, 9, 2, ...) prefix used by the claim,
   and the anchor convergents q_19 = 397573379, q_21 = 6586818670,
   q_22 = 65470613321, q_23 = 137528045312, plus the integer identity
   10*q_21 = q_22 + q_19 (which alone forces c_21 <= 9 below q_22).
2. Sign pattern and monotonicity: eta_j = (-1)^j beta_j certified for
   j = 16..22 (no enclosure straddles zero), beta_16 > ... > beta_22.
3. Threshold: eps* > 2.44e-9 certified, and the exact stack identity
   eps* = 15 beta_19 + 10 beta_21 + beta_22, so every admissible pair
   (c_19 <= 15, c_21 <= 9) has beta-sum strictly below eps*.
4. Wrap exclusion: max E = beta_1 - beta_21 < beta_1 - beta_22 < 1/2,
   the last bound as an exact form comparison (beta_21 > beta_22 by
   check 2; the corrected justification of the E in (-eps*, 0)
   step; "|E| < 1" alone would not exclude the wrap branch).
5. Pair table: all 159 admissible pairs (c_19, c_21) != (0, 0) have
   b = c_19 q_19 + c_21 q_21 < q_22 and the exact integer ceil
   identity ceil(b theta) = c_19 p_19 + c_21 p_21, i.e. the margin is
   exactly additive: delta(b) = c_19 beta_19 + c_21 beta_21.
6. Completeness (the heart): an exact branch-and-bound enumeration
   over the full Ostrowski digit space of [1, q_22) -- adjacency-aware
   suffix hulls, every pruning decision a certified sign of an integer
   linear form in theta -- returns the set of ALL b in [1, q_22) with
   delta(b) < eps*, and that set is EXACTLY the 159 admissible pairs.
   This is an independent complete enumeration, not a replay of the
   proof's telescope argument; its one shared premise -- the
   wrap-exclusion bound max E < 1 - bar -- is certified in-run
   against the enumerator's exact hull maximum.
7. Sharpness: b* = q_21 - q_18 = q_17 + q_20 attains delta(b*) = eps*
   as an integer form identity (support {17, 20}), so the threshold
   cannot be raised by any amount; strict < excludes b*.
8. Harness falsifiability: the branch-and-bound enumerator is
   cross-checked against a direct exhaustive scan at a small cap
   (all b < q_13, bar beta_10; --quick trims to b < q_11, bar beta_8),
   and a mutated threshold (eps* widened past beta_17's rung) must and
   does admit new hits outside the pair set.

Exact arithmetic only (integers and Fractions; no floats). Every
inequality is decided by a certified log2(3) enclosure with automatic
precision escalation; equalities of linear forms are integer
identities. Deterministic. Exit 0 iff all checks pass.

Runtime: under a second quick, ~2 s full (the full mode only widens
the cross-check scan of check 8).
"""

import sys
from fractions import Fraction

from tools import Checker, evidence_parser
from tools.core.exactlog import log2_enclosure

# ---------------------------------------------------------------- #
# Certified linear forms a + b*theta, theta = log2 3.              #
# A form is an (a, b) pair of integers; its sign is decided by a    #
# certified enclosure of theta with automatic escalation.           #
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
        """Exact rational (lo, hi) enclosing a + b*theta."""
        a, b = form
        if b >= 0:
            return a + b * self.lo, a + b * self.hi
        return a + b * self.hi, a + b * self.lo

    def sign(self, form):
        """Certified sign of a + b*theta; zero only for the zero form."""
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
        """Certified f < g on forms."""
        return self.sign(sub(f, g)) < 0

    def ceil_of_multiple(self, b):
        """Certified ceil(b*theta) for a positive integer b."""
        for _ in range(8):
            lo = b * self.lo
            hi = b * self.hi
            c_lo = -((-lo.numerator) // lo.denominator)  # ceil(lo)
            c_hi = -((-hi.numerator) // hi.denominator)  # ceil(hi)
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
    """Exact CF terms and convergents of theta = log2 3.

    Returns (a, p, q, eta) where a[j] is the j-th partial quotient
    (a[0] = 1), p[j]/q[j] the convergents, and eta[j] the linear form
    q_j*theta - p_j (sign (-1)^j certified per index).
    """
    a = [1]
    p = [1]
    q = [1]
    eta = [(-1, 1)]  # theta - 1
    # virtual index -1: p = 1, q = 0, eta = -1
    prev_p, prev_q, prev_eta = 1, 0, (-1, 0)
    for j in range(depth):
        # a_{j+1} = floor(beta_{j-1} / beta_j); betas alternate sign,
        # so beta_{j-1}/beta_j = -prev_eta/eta elementwise on enclosures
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
    """floor(beta_{j-1}/beta_j) = floor(-eta_{j-1}/eta_j), certified."""
    for _ in range(8):
        lo1, hi1 = theta.interval(eta_prev)
        lo2, hi2 = theta.interval(eta_cur)
        # betas: |eta| -- normalize both intervals to positive values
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
    # legality: c_0 <= a_1 - 1; c_j <= a_{j+1}; c_j = a_{j+1} => c_{j-1} = 0
    if digits[0] > a[1] - 1:
        raise AssertionError(f'c_0 out of range for {b}')
    for j in range(1, top + 1):
        if digits[j] > a[j + 1]:
            raise AssertionError(f'c_{j} above cap for {b}')
        if digits[j] == a[j + 1] and digits[j - 1] != 0:
            raise AssertionError(f'adjacency violated at {j} for {b}')
    return digits


def enumerate_hits(theta, a, q, eta, top, bar):
    """All b in [1, q_{top+1}) with delta(b) strictly below the form `bar`.

    Complete branch-and-bound over Ostrowski digit vectors c_0..c_top,
    LOW index first, so the undetermined part of E(b) is the high-index
    tail, whose adjacency-aware hull is telescope-small. State: whether
    the previous digit was nonzero (a digit may take its cap a_{j+1}
    only when the digit below it is zero). Tail hulls are the exact
    extrema of sum_{i>=j} c_i eta_i over admissible completions, so
    pruning is sound and the enumeration is exhaustive. A value b is a
    hit iff E(b) lies in (-bar, 0) -- the wrap branch E in
    (1 - bar, 1) is empty because max E < 1 - bar, certified below
    against the enumerator's own exact hull maximum.
    """
    # tail hulls: tail_min/tail_max[j][prev_nonzero] over indices
    # j..top; entry j = top+1 is the empty tail
    tail_min = [[ZERO, ZERO] for _ in range(top + 2)]
    tail_max = [[ZERO, ZERO] for _ in range(top + 2)]
    for j in range(top, -1, -1):
        cap = a[1] - 1 if j == 0 else a[j + 1]
        for prev_nonzero in (0, 1):
            top_digit = cap - 1 if (prev_nonzero and cap > 0) else cap
            best_min, best_max = None, None
            for d in range(top_digit + 1):
                contrib = scale(d, eta[j])
                lo = add(contrib, tail_min[j + 1][1 if d else 0])
                hi = add(contrib, tail_max[j + 1][1 if d else 0])
                if best_min is None or theta.less(lo, best_min):
                    best_min = lo
                if best_max is None or theta.less(best_max, hi):
                    best_max = hi
            tail_min[j][prev_nonzero] = best_min
            tail_max[j][prev_nonzero] = best_max
    # wrap-exclusion premise: hits are read in (-bar, 0) mod 1, so
    # completeness needs the wrap branch E in (1 - bar, 1) empty --
    # certify max E < 1 - bar on the exact full-range hull
    if not theta.less(tail_max[0][0], sub((1, 0), bar)):
        raise AssertionError('wrap-exclusion premise failed: '
                             'hull max E >= 1 - bar')
    neg_bar = scale(-1, bar)
    hits = []

    def ascend(j, e_form, b_partial, prev_nonzero):
        if j > top:
            if b_partial > 0 and theta.sign(e_form) < 0 \
                    and theta.less(neg_bar, e_form):
                hits.append(b_partial)
            return
        # prune iff the reachable hull cannot meet the open window
        # (-bar, 0): all reachable E >= 0, or all reachable E <= -bar
        reach_lo = add(e_form, tail_min[j][prev_nonzero])
        reach_hi = add(e_form, tail_max[j][prev_nonzero])
        if theta.sign(reach_lo) >= 0:
            return
        if not theta.less(neg_bar, reach_hi):
            return
        cap = a[1] - 1 if j == 0 else a[j + 1]
        top_digit = cap - 1 if (prev_nonzero and cap > 0) else cap
        for d in range(top_digit + 1):
            ascend(j + 1, add(e_form, scale(d, eta[j])),
                   b_partial + d * q[j], 1 if d else 0)

    ascend(0, ZERO, 0, 0)
    return sorted(hits)


def scan_hits(theta, limit, bar):
    """Direct exhaustive scan: all b in [1, limit) with delta(b) < bar.

    Accumulates the fractional part of b*theta as an exact rational
    interval; the interval width stays far below every margin in
    range, so each comparison is certified.
    """
    bar_lo, bar_hi = theta.interval(bar)
    frac_lo = Fraction(0)
    frac_hi = Fraction(0)
    step_lo = theta.lo - 1  # fractional part of theta
    step_hi = theta.hi - 1
    hits = []
    for b in range(1, limit):
        frac_lo += step_lo
        frac_hi += step_hi
        if frac_lo >= 1:
            frac_lo -= 1
            frac_hi -= 1
        if not (frac_hi - frac_lo < Fraction(1, 10**30)):
            raise AssertionError('scan interval degraded')
        delta_lo = 1 - frac_hi
        delta_hi = 1 - frac_lo
        if delta_hi < bar_lo:
            hits.append(b)
        elif delta_lo < bar_hi:
            # interval overlap (e.g. delta(b) equals the bar exactly, as
            # a convergent-difference witness does): resolve by the
            # exact linear form, strict below the bar only
            delta_form = (theta.ceil_of_multiple(b), -b)
            if theta.less(delta_form, bar):
                hits.append(b)
    return hits


def main():
    parser = evidence_parser(
        'Verify L187: rung-sum completeness at the (19, 22) instance.')
    arguments = parser.parse_args()
    checker = Checker()
    theta = ThetaContext()

    # ---- 1. ladder regression
    a, p, q, eta = cf_ladder(theta, 24)
    checker.check(
        'CF tail (a_19..a_23) = (1, 15, 1, 9, 2)',
        (a[19], a[20], a[21], a[22], a[23]) == (1, 15, 1, 9, 2))
    checker.check(
        'anchor convergents q_19, q_21, q_22, q_23',
        (q[19], q[21], q[22], q[23]) == (397573379, 6586818670,
                                         65470613321, 137528045312))
    checker.check('identity 10*q_21 = q_22 + q_19',
                  10 * q[21] == q[22] + q[19])

    # beta_j as forms: (-1)^j * eta_j
    beta = [scale((-1) ** j, eta[j]) for j in range(len(eta))]

    # ---- 2. sign pattern and monotonicity
    signs_ok = all(theta.sign(eta[j]) == (1 if j % 2 == 0 else -1)
                   for j in range(16, 23))
    checker.check('eta_j sign pattern (-1)^j certified, j = 16..22',
                  signs_ok)
    mono_ok = all(theta.less(beta[j + 1], beta[j]) for j in range(16, 22))
    checker.check('beta_16 > beta_17 > ... > beta_22', mono_ok)

    # ---- 3. threshold eps*
    eps_star = add(beta[18], beta[21])
    checker.check('eps* > 2.44e-9 certified',
                  theta.interval(eps_star)[0] > Fraction(244, 10**11))
    stack = add(scale(15, beta[19]), add(scale(10, beta[21]), beta[22]))
    checker.check('stack identity eps* = 15 b19 + 10 b21 + b22',
                  eps_star == stack)
    max_pair = add(scale(15, beta[19]), scale(9, beta[21]))
    checker.check('every admissible pair sum < eps*',
                  theta.less(max_pair, eps_star))

    # ---- 4. wrap exclusion
    max_e = sub(beta[1], beta[22])
    checker.check('max E = beta_1 - beta_21 < beta_1 - beta_22 < 1/2',
                  theta.interval(max_e)[1] < Fraction(1, 2))

    # ---- 5. pair table: exact additive margins
    pair_b = {}
    table_ok = True
    for c19 in range(16):
        for c21 in range(10):
            if (c19, c21) == (0, 0):
                continue
            b = c19 * q[19] + c21 * q[21]
            pair_b[b] = (c19, c21)
            if b >= q[22]:
                table_ok = False
            if theta.ceil_of_multiple(b) != c19 * p[19] + c21 * p[21]:
                table_ok = False
    checker.check('159 admissible pairs, all below q_22, ceil identity '
                  'delta(b) = c19 b19 + c21 b21 exact',
                  table_ok and len(pair_b) == 159)

    # ---- 6. completeness by complete branch-and-bound enumeration
    hits = enumerate_hits(theta, a, q, eta, 21, eps_star)
    checker.check('branch-and-bound hit set == the 159-pair set',
                  hits == sorted(pair_b))

    # ---- 7. sharpness: q_21 - q_18 attains eps* exactly
    b_star = q[21] - q[18]
    checker.check('witness identity q_21 - q_18 = q_17 + q_20',
                  b_star == q[17] + q[20])
    checker.check('ceil(b* theta) = p_21 - p_18 (so delta(b*) = eps* '
                  'as an integer identity)',
                  theta.ceil_of_multiple(b_star) == p[21] - p[18])
    checker.check('b* excluded from the strict-< hit set',
                  b_star not in set(hits))
    digits_star = ostrowski_digits(b_star, q, a, 21)
    support_star = [j for j, d in enumerate(digits_star) if d]
    checker.check('b* support is {17, 20}', support_star == [17, 20])

    # ---- 8. harness falsifiability
    scan_top = 13 if not arguments.quick else 11
    bar_idx = 10 if not arguments.quick else 8
    small_hits = enumerate_hits(theta, a, q, eta, scan_top - 1,
                                beta[bar_idx])
    brute = scan_hits(theta, q[scan_top], beta[bar_idx])
    checker.check(
        f'enumerator == direct scan below beta_{bar_idx} on [1, q_{scan_top})',
        small_hits == brute)
    widened = add(beta[17], beta[21])  # a bar past beta_17's rung
    mutated = enumerate_hits(theta, a, q, eta, 21, widened)
    checker.check('mutated (widened) bar admits hits outside the pair '
                  'set -- the enumerator can falsify',
                  any(b not in pair_b for b in mutated))

    return checker.finish()


if __name__ == '__main__':
    sys.exit(main())
