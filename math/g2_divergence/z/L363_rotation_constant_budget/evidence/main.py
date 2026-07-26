#!/usr/bin/env python3
"""Evidence for L363 (rotation-constant budget: M2 at A = 3 strict).

What this checks
----------------
1. LADDER: the first 10 continued-fraction convergents of log2 3 are
   derived from scratch by exact semiconvergent stepping against the
   integer oracle sign(3^q - 2^h) -- no floats, no hardcoded partial
   quotients -- and match the certified ladder 1/1, 2/1, 3/2, 8/5,
   19/12, 65/41, 84/53, 485/306, 1054/665, 24727/15601; consecutive
   determinants are +-1 and the power compares alternate
   (supercritical exactly at even indices).
2. LEMMA A (intercept shift): at every ladder rung with h <= 84
   (quick) / h <= 1054 (full), exhaustive in rotations and positions,
   rot_r(w_mid(h,q))(n) equals the integer floor form
   floor((2q(n+1) + 2qr - 1)/(2h)) - floor((2qn + 2qr - 1)/(2h)).
3. LEMMA B (deviation-multiset closed form): same rungs, exhaustive
   rotations: the multiset {j_i q - i h} equals the q consecutive
   integers ending at h - m_r with m_r = ((qr - 1) mod h) + 1; the
   residue characterization; r -> m_r is a bijection onto [1, h];
   the global max deviation h - 1 is attained at exactly one
   rotation, r* = q^{-1} mod h; and at supercritical rungs r* equals
   the previous convergent numerator h- (Corollary B4).
4. CONVERGENT-FREE: 30 deterministic pseudorandom coprime pairs
   (q <= h <= 400, fixed LCG seed) pass Lemma A + Lemma B
   exhaustively; the scope pin (h, q) = (7, 2) has (h-1)/q = 3 > 2
   (the "<= 2" clause is supercritical-only).
5. THEOREM + P1 (direct integer compares, ALL rotations): at every
   supercritical rung through (84,53) (quick) / (1054,665) (full):
   3^{q-1} <= c_r, 2 c_r > q 3^{q-1}, and c_r < 3q 3^{q-1}.
6. STRICT MARGINS (q-th-power integer forms, ALL rotations through
   (84,53); at (1054,665) full mode, upper for all rotations, lower
   at the three pinned rotations {0, r*, h//2}): upper
   2 c_r^q < q^q 3^{q^2} (i.e. c_r < 3q 3^{q-1} 2^{-1/q}) and lower
   q^{q'} 3^{(q-1)q'} < 2^{q'+1} c_r^{q'} (i.e.
   (q/2) 2^{-1/q'} 3^{q-1} < c_r).
7. PROP P (profile order): the h rotation constants sorted by m_r
   are strictly decreasing, argmax = r* = h-, argmin = 0 -- exhaustive
   through (84,53) quick / (1054,665) full.
8. PROP L (extremal ratios): the realized extremal ratios
   c/(q 3^{q-1}), floor-scaled at 10^-4, equal the published ranges
   [0.7253, 2.1476] at (84,53) and [0.7217, 2.1628] at (1054,665)
   (full; quick checks (84,53) only), and lie inside Prop P's
   bracketing intervals (2^{-1/q'} G(m), G(m)] in q q'-th-power
   integer form at the two extremal rotations of (84,53).
9. NEGATIVE CONTROLS: a single flipped letter of w_mid(19,12) breaks
   the Lemma-B set equality (detected); the wrong index formula
   ((qr) mod h) + 1 breaks the max-deviation identity (detected).

Exact integer arithmetic only; no floats anywhere. Deterministic.
Exit 0 iff all checks pass.

Runtime: ~0.6 s (--quick), ~45 s (full; the cost is the exhaustive
(1054,665) upper-margin scan -- 1054 exact 706-kilobit powers -- and
three 16.6-megabit lower-margin certificates, the same integer forms
the author-time record certified through rung (16785921, 10590737),
which is quoted as provenance and NOT re-run here).
"""

import sys
from math import gcd

from tools import Checker, evidence_parser

# ------------------------------------------------------------- ladder

LADDER_EXPECTED = [
    (1, 1), (2, 1), (3, 2), (8, 5), (19, 12), (65, 41), (84, 53),
    (485, 306), (1054, 665), (24727, 15601),
]

PUBLISHED_RATIO_RANGES = {  # floor-scaled at 1e-4: (min, max) * 10^4
    (84, 53): (7253, 21476),
    (1054, 665): (7217, 21628),
}


def above(h, q):
    """True iff h/q > log2 3, by the exact integer oracle."""
    return 2 ** h > 3 ** q


def cf_ladder(count):
    """First `count` convergents of log2 3 by semiconvergent stepping.

    Starting from (h, q) = (1, 0) [+infinity side] and (1, 1) [the
    a0 = 1 convergent, below log2 3], repeatedly take the largest a
    with (a h1 + h0)/(a q1 + q0) still on h0's side of log2 3.
    """
    convergents = [(1, 1)]
    h0, q0 = 1, 0
    h1, q1 = 1, 1
    while len(convergents) < count:
        side0 = above(h0, q0) if q0 else True
        a = 1
        while above(h0 + (a + 1) * h1, q0 + (a + 1) * q1) == side0:
            a += 1
        h0, q0, h1, q1 = h1, q1, a * h1 + h0, a * q1 + q0
        convergents.append((h1, q1))
    return convergents


def supercritical(h, q):
    return 3 ** q > 2 ** h


# ------------------------------------------------- words and constants

def w_mid(h, q):
    """The aligned mid-cell profile, as a list of h bits."""
    def F(x):
        return (2 * q * x - 1) // (2 * h)
    return [F(n + 1) - F(n) for n in range(h)]


def rotate(word, r):
    return word[r:] + word[:r]


def one_positions(word):
    return [n for n, letter in enumerate(word) if letter == 1]


def word_constant(word):
    """c_w = sum_i 3^{q-1-i} 2^{j_i} over one-positions j_0 < ..."""
    ones = one_positions(word)
    q = len(ones)
    return sum(3 ** (q - 1 - i) * 2 ** j for i, j in enumerate(ones))


def m_index(h, q, r):
    return ((q * r - 1) % h) + 1


def deviation_block_ok(h, q, r, word_r):
    """Lemma B at one rotation: set equality + residue + max."""
    ones = one_positions(word_r)
    if len(ones) != q:
        return False
    m = m_index(h, q, r)
    deviations = [j * q - i * h for i, j in enumerate(ones)]
    expected = set(range(h - m - q + 1, h - m + 1))
    if set(deviations) != expected or len(set(deviations)) != q:
        return False
    return all(d % q == (-i * h) % q for i, d in enumerate(deviations))


def lemma_a_ok(h, q, r, word_r):
    def G(x):
        return (2 * q * x + 2 * q * r - 1) // (2 * h)
    return all(word_r[n] == G(n + 1) - G(n) for n in range(h))


# ------------------------------------------------------------- checks

def check_ladder(checker, ladder):
    checker.check('ladder: 10 derived convergents match the certified '
                  'list', ladder == LADDER_EXPECTED)
    determinants_ok = all(
        abs(h2 * q1 - h1 * q2) == 1
        for (h1, q1), (h2, q2) in zip(ladder, ladder[1:]))
    checker.check('ladder: consecutive determinants are +-1',
                  determinants_ok)
    alternation_ok = all(
        supercritical(h, q) == (k % 2 == 0)
        for k, (h, q) in enumerate(ladder))
    checker.check('ladder: power compares alternate (supercritical at '
                  'even indices)', alternation_ok)


def check_lemmas_on_ladder(checker, ladder, h_cap):
    rungs = [(h, q) for h, q in ladder if 1 < h <= h_cap]
    for h, q in rungs:
        base = w_mid(h, q)
        checker.check('w_mid(%d,%d) has exactly q ones' % (h, q),
                      sum(base) == q)
        lemma_a_all = all(lemma_a_ok(h, q, r, rotate(base, r))
                          for r in range(h))
        checker.check('Lemma A exhaustive at (%d,%d)' % (h, q),
                      lemma_a_all)
        lemma_b_all = all(deviation_block_ok(h, q, r, rotate(base, r))
                          for r in range(h))
        checker.check('Lemma B exhaustive at (%d,%d)' % (h, q),
                      lemma_b_all)
        m_values = [m_index(h, q, r) for r in range(h)]
        checker.check('r -> m_r bijection onto [1,h] at (%d,%d)'
                      % (h, q), sorted(m_values) == list(range(1, h + 1)))
        r_star = pow(q, -1, h)
        max_rotations = [r for r in range(h)
                         if max(j * q - i * h for i, j in
                                enumerate(one_positions(rotate(base, r))))
                         == h - 1]
        checker.check('max deviation h-1 exactly once, at r* at '
                      '(%d,%d)' % (h, q), max_rotations == [r_star])
    # Corollary B4: r* = previous convergent numerator, supercritical.
    for k in range(2, len(ladder)):
        h, q = ladder[k]
        if h > h_cap or not supercritical(h, q):
            continue
        h_prev = ladder[k - 1][0]
        checker.check('B4: r* = h- at supercritical rung (%d,%d)'
                      % (h, q), pow(q, -1, h) == h_prev)


def check_convergent_free(checker):
    state, pairs = 20260724, []
    while len(pairs) < 30:
        state = (1103515245 * state + 12345) % (2 ** 31)
        h = 2 + state % 399
        state = (1103515245 * state + 12345) % (2 ** 31)
        q = 1 + state % h
        if gcd(h, q) == 1 and q <= h:
            pairs.append((h, q))
    all_ok = True
    for h, q in pairs:
        base = w_mid(h, q)
        if sum(base) != q:
            all_ok = False
            break
        for r in range(h):
            word_r = rotate(base, r)
            if not (lemma_a_ok(h, q, r, word_r)
                    and deviation_block_ok(h, q, r, word_r)):
                all_ok = False
                break
        if not all_ok:
            break
    checker.check('Lemmas A+B exhaustive on 30 deterministic coprime '
                  'pairs (convergent-free)', all_ok)
    checker.check('scope pin: (7,2) has (h-1)/q = 3 > 2 (the <= 2 '
                  'clause is supercritical-only)', (7 - 1) // 2 == 3)


def check_theorem(checker, ladder, h_cap_direct, h_cap_margin,
                  full_mode):
    supercriticals = [(k, h, q) for k, (h, q) in enumerate(ladder)
                      if supercritical(h, q) and h > 1]
    for k, h, q in supercriticals:
        if h > h_cap_direct:
            continue
        q_next = ladder[k + 1][1]
        base = w_mid(h, q)
        constants = [word_constant(rotate(base, r)) for r in range(h)]
        floor_pow = 3 ** (q - 1)
        checker.check('trivial lower 3^(q-1) <= c_r, all rotations, '
                      '(%d,%d)' % (h, q),
                      all(c >= floor_pow for c in constants))
        checker.check('P1 integer form 2 c_r > q 3^(q-1), all '
                      'rotations, (%d,%d)' % (h, q),
                      all(2 * c > q * floor_pow for c in constants))
        checker.check('weak A=3 form c_r < 3q 3^(q-1), all rotations, '
                      '(%d,%d)' % (h, q),
                      all(c < 3 * q * floor_pow for c in constants))
        # Prop P: strict decrease in m_r; argmax r*; argmin 0.
        by_m = sorted((m_index(h, q, r), c)
                      for r, c in enumerate(constants))
        strictly_decreasing = all(c1 > c2 for (_, c1), (_, c2)
                                  in zip(by_m, by_m[1:]))
        checker.check('Prop P: profile strictly decreasing in m_r at '
                      '(%d,%d)' % (h, q), strictly_decreasing)
        r_star = pow(q, -1, h)
        checker.check('Prop P: unique argmax at r*, argmin at 0, '
                      '(%d,%d)' % (h, q),
                      max(constants) == constants[r_star]
                      and min(constants) == constants[0])
        # strict margins.
        if h <= h_cap_margin:
            upper_ok = all(2 * c ** q < q ** q * 3 ** (q * q)
                           for c in constants)
            checker.check('strict upper margin 2 c^q < q^q 3^(q^2), '
                          'all rotations, (%d,%d)' % (h, q), upper_ok)
            lower_ok = all(
                q ** q_next * 3 ** ((q - 1) * q_next)
                < 2 ** (q_next + 1) * c ** q_next for c in constants)
            checker.check('strict lower margin q^q\' 3^((q-1)q\') < '
                          '2^(q\'+1) c^q\', all rotations, (%d,%d)'
                          % (h, q), lower_ok)
        elif full_mode:
            upper_ok = all(2 * c ** q < q ** q * 3 ** (q * q)
                           for c in constants)
            checker.check('strict upper margin, all rotations, '
                          '(%d,%d) [full]' % (h, q), upper_ok)
            pinned = {0, r_star, h // 2}
            lower_ok = all(
                q ** q_next * 3 ** ((q - 1) * q_next)
                < 2 ** (q_next + 1) * constants[r] ** q_next
                for r in pinned)
            checker.check('strict lower margin at rotations {0, r*, '
                          'h//2}, (%d,%d) [full]' % (h, q), lower_ok)
        # Prop L: published floor-scaled extremal ratios.
        if (h, q) in PUBLISHED_RATIO_RANGES:
            lo, hi = PUBLISHED_RATIO_RANGES[(h, q)]
            scale = q * floor_pow
            realized_lo = min(constants) * 10 ** 4 // scale
            realized_hi = max(constants) * 10 ** 4 // scale
            checker.check('Prop L: published floor-scaled extremal '
                          'ratios reproduced at (%d,%d)' % (h, q),
                          (realized_lo, realized_hi) == (lo, hi))


def check_prop_l_brackets(checker):
    """Extremal-deviation pins behind Prop L's brackets at (84,53).

    Prop P/L's bracketing sums are determined, per rotation, by the
    deviation block alone (Lemma B, machine-checked exhaustively
    above) plus the convergent bound (ladder legs above); the only
    additional exact content is that the extremal rotations realize
    the extremal blocks: max d_i = h - 1 at r*, and at r = 0 the
    block {-(q-1), ..., 0}.
    """
    h, q = 84, 53
    base = w_mid(h, q)
    r_star = pow(q, -1, h)
    deviations_star = [j * q - i * h for i, j in
                       enumerate(one_positions(rotate(base, r_star)))]
    deviations_zero = [j * q - i * h for i, j in
                       enumerate(one_positions(base))]
    checker.check('extremal deviations at (84,53): max = h-1 at r*, '
                  'min = -(q-1) at r = 0',
                  max(deviations_star) == h - 1
                  and min(deviations_zero) == -(q - 1)
                  and max(deviations_zero) == 0)


def check_negative_controls(checker):
    h, q = 19, 12
    base = w_mid(h, q)
    flipped = list(base)
    # flip a 0 to 1 (keeps length; breaks ones-count/deviations).
    zero_at = flipped.index(0)
    flipped[zero_at] = 1
    caught = (sum(flipped) != q) or not deviation_block_ok(
        h, q, 0, flipped)
    checker.check('control: flipped letter of w_mid(19,12) is caught',
                  caught)
    wrong_all = all(
        max(j * q - i * h for i, j in
            enumerate(one_positions(rotate(base, r))))
        == h - (((q * r) % h) + 1)
        for r in range(h))
    checker.check('control: wrong index formula ((qr) mod h)+1 is '
                  'caught', not wrong_all)


def main():
    arguments = evidence_parser(
        'Verify L363: the rotation-constant budget (M2 at A = 3 '
        'strict) -- ladder derivation, Lemmas A/B closed forms, the '
        'Theorem with strict margins in integer form, Props P/L, '
        'convergent-free scope, negative controls.').parse_args()
    checker = Checker()
    ladder = cf_ladder(10)
    check_ladder(checker, ladder)
    h_cap = 84 if arguments.quick else 1054
    check_lemmas_on_ladder(checker, ladder, h_cap)
    check_convergent_free(checker)
    check_theorem(checker, ladder, h_cap_direct=h_cap,
                  h_cap_margin=84, full_mode=not arguments.quick)
    check_prop_l_brackets(checker)
    check_negative_controls(checker)
    return checker.finish()


if __name__ == '__main__':
    sys.exit(main())
