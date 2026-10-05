#!/usr/bin/env python3
"""Evidence for L441 (the CF lock's partial closing theorem).

What this checks
----------------
1. LADDER + SPINE: the first 10 continued-fraction convergents of
   log2 3 are derived from scratch by exact semiconvergent stepping
   against the integer oracle sign(3^q - 2^h) and match the certified
   ladder; determinants are +-1 (C1); straddle sides alternate with
   term 10 subcritical (C2); the recursion h_{k+1} = a h_k + h_{k-1}
   recovers integer partial quotients [1, 2, 2, 3, 1, 5, 2, 23] (C3).
2. LEMMA S zero windows: (S1) at supercritical rungs (3,2), (19,12),
   (84,53) the canonical word W equals the aligned comparator M on
   the FULL window [1, h'-2] with the single n = 0 boundary defect;
   at (1054,665) the window is checked to 3000 (quick) / the full
   h'-2 = 24725 (full). (S2) at subcritical rungs (2,1), (8,5),
   (65,41), (485,306) the first defect sits exactly at n = h + h' - 1
   (realized {4, 26, 148, 1538}).
3. LEMMA S quadratic bound (S3): the integer form d(L) h h' <=
   2(L+1)^2 + 4(L+1)h + 2hh' on an L grid to 26000 at all four
   supercritical rungs; realized tightness pin d(26000) = 12983 at
   (84,53), within a factor 4 of the bound.
4. CONTROLS: (S4) the anti-aligned phase at (84,53) realizes >=
   (h'-2)/h defects (alignment is load-bearing); (S5) the constant-
   (1/4) variant of S3 FAILS at (84,53) L = 26000 (named failing
   input for the constants (2,4,2)); a flipped comparator letter at
   (19,12) breaks the zero window (caught).
5. S6 INTERCEPT BATTERY ((R-b) door data): twelve (gamma, rung)
   cells -- gamma in {0, 1/2, 1/3, 5/8, (h-q)/h +- 2^-20} at (19,12)
   L = 63 and (84,53) L = 483 -- computed under the two-sided bracket
   665/1054 < beta < 15601/24727: best-rotation defects <= 4, zero
   ambiguous letters.
6. LEMMA D: (D1) D q' < 2^h at all 9 consecutive pairs, both signs;
   (D2) rotation-constant data at the kill rungs via an incremental
   rotation recurrence cross-checked against direct accumulation:
   c_mid bits {88, 1062}, c_max bits {90, 1063}, argmax rotation =
   previous convergent numerator {65, 485}, realizer of the aligned
   rotation negative with floor pins {-6144, -3664766}, and the crude
   bound c_r < 2^{h-q} 3^q (hence bits <= 2h - q + 1) for EVERY
   rotation at every supercritical rung through (1054,665);
   (D3) the budget bits(D 2^b0 + c) <= max(h + b0 - floor(log2 q'),
   2h - q + 1) + 1 at all 14 kill rows for c in {c_mid, c_max}.
7. THEOREM L: (L1) all 14 recorded kill rows are in-window and the
   kill fires under BOTH the recorded constant c_mid and the repaired
   c_max; (L2) the exact boundary: L(23683) = 24725 = h' - 2
   (equality) and L(23684) = 24726 > 24725 (exits; the recorded prose
   value 24728 is corrected here); (L3) the FULL per-scale sweep
   b0 = 1..23683 at (1054,665) under c_max, no monotonicity shortcut
   (quick strides by 37 but always includes 1..100, the 14 rows, and
   23600..23683).

Exact integer/rational arithmetic only; no floats anywhere.
Deterministic. Exit 0 iff all checks pass.

Runtime: ~0.2 s in both modes (the full-mode extras -- the complete
S1 window at (1054,665) and the complete 23683-scale sweep -- stay
sub-second; quick strides the sweep and caps that window at 3000).
"""

import sys
from fractions import Fraction

from tools import Checker, evidence_parser

LADDER_EXPECTED = [
    (1, 1), (2, 1), (3, 2), (8, 5), (19, 12), (65, 41), (84, 53),
    (485, 306), (1054, 665), (24727, 15601),
]
QUOTIENTS_EXPECTED = [1, 2, 2, 3, 1, 5, 2, 23]
SUP_RUNGS = [(3, 2, 8), (19, 12, 65), (84, 53, 485), (1054, 665, 24727)]
SUB_RUNGS = [(2, 1, 3), (8, 5, 19), (65, 41, 84), (485, 306, 1054)]
KILL_ROWS = [
    (84, 53, 485, 306, [1, 5, 10, 20, 40, 60]),
    (1054, 665, 24727, 15601, [60, 100, 400, 1000, 5000, 10000,
                               23000, 23683]),
]
W_HORIZON = 26000

PINS = {
    's2_first_defect': {2: 4, 8: 26, 65: 148, 485: 1538},  # = h + h' - 1
    's3_d26000': 12983,                # defects at (84,53), L = 26000
    's6_max_defects': 4,               # battery best-rotation worst case
    'd2_c_mid_bits': {84: 88, 1054: 1062},
    'd2_c_max_bits': {84: 90, 1054: 1063},
    'd2_argmax_rotation': {84: 65, 1054: 485},   # = previous conv. numerator
    'd2_realizer_floor': {84: -6144, 1054: -3664766},
    'l2_boundary': {23683: 24725, 23684: 24726},  # exact L values, c_max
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


def mechanical_word(L):
    """W(n) = e(n+1) - e(n), e(n) = max{j : 3^j <= 2^n}; exact."""
    w = []
    e_prev = 0
    e = 0
    p3 = 1
    p2 = 1
    for _n in range(1, L + 1):
        p2 *= 2
        while p3 * 3 <= p2:
            p3 *= 3
            e += 1
        w.append(e - e_prev)
        e_prev = e
    return w


def aligned_word(h, q, L, sup):
    """Aligned mid-cell comparator: intercept s/(2h), s = -1
    supercritical / +1 subcritical; exact integer floors."""
    s = -1 if sup else 1
    return [(2 * q * (n + 1) + s) // (2 * h) - (2 * q * n + s) // (2 * h)
            for n in range(L)]


def word_constant(w):
    """c_w = sum_i 3^{q-1-i} 2^{j_i} over one-positions, by the affine
    accumulation: following w maps x -> (3^q x + c_w)/2^len(w)."""
    c, b = 0, 1
    for bit in w:
        if bit:
            c = 3 * c + b
        b *= 2
    return c


def rotation_constants(w):
    """Constants of all left rotations of w, by the exact recurrence
    c' = c/2 (leading 0) or c' = 3(c - 3^{q-1})/2 + 2^{h-1} (leading
    1), seeded and cross-checked with direct accumulation."""
    h, q = len(w), sum(w)
    top = 3 ** (q - 1)
    half = 2 ** (h - 1)
    cs = [word_constant(w)]
    cur = w
    for _r in range(h - 1):
        c = cs[-1]
        if cur[0]:
            c = 3 * (c - top) // 2 + half
        else:
            c //= 2
        cs.append(c)
        cur = cur[1:] + cur[:1]
    return cs


def gamma_word(g, L, lo, hi):
    """W_gamma letters computed under the two-sided rational bracket
    lo < beta < hi; a letter is None (ambiguous) if the bracket
    floors disagree."""
    flo = [(n * lo + g).__floor__() for n in range(L + 1)]
    fhi = [(n * hi + g).__floor__() for n in range(L + 1)]
    letters = []
    ambiguous = 0
    for n in range(L):
        if flo[n] == fhi[n] and flo[n + 1] == fhi[n + 1]:
            letters.append(flo[n + 1] - flo[n])
        else:
            letters.append(None)
            ambiguous += 1
    return letters, ambiguous


def check_spine(checker, ladder):
    checker.check('ladder: 10 convergents re-derived from scratch match '
                  'the certified ladder', ladder == LADDER_EXPECTED)
    checker.check('C1 determinant |q\'h - qh\'| = 1 at all 9 pairs',
                  all(abs(q2 * h1 - q1 * h2) == 1 for (h1, q1), (h2, q2)
                      in zip(ladder, ladder[1:])))
    sides = [3 ** q > 2 ** h for h, q in ladder]
    checker.check('C2 straddle alternates; term 10 subcritical',
                  all(a != b for a, b in zip(sides, sides[1:]))
                  and sides[0] and not sides[-1])
    quotients = []
    ok = True
    for i in range(2, len(ladder)):
        h_pp, h_p, h = ladder[i - 2][0], ladder[i - 1][0], ladder[i][0]
        a, r = divmod(h - h_pp, h_p)
        if r != 0 or a < 1 or h - h_p < h_pp:
            ok = False
        quotients.append(a)
    checker.check('C3 recursion h_{k+1} = a h_k + h_{k-1}, quotients '
                  '[1,2,2,3,1,5,2,23], gaps >= h_{k-1}',
                  ok and quotients == QUOTIENTS_EXPECTED)


def check_lemma_s(checker, W, quick):
    ok = True
    for h, q, h2 in SUP_RUNGS:
        window = h2 - 2 if not (quick and h == 1054) else 3000
        window = min(window, len(W))
        M = aligned_word(h, q, window, sup=True)
        defects = [n for n in range(window) if W[n] != M[n]]
        if defects != [0]:
            ok = False
    checker.check('S1 supercritical zero window [1, h\'-2], single n = 0 '
                  'boundary defect, all four rungs', ok)

    ok = True
    for h, q, h2 in SUB_RUNGS:
        scan = h + h2 + 50
        M = aligned_word(h, q, scan, sup=False)
        first = next((n for n in range(scan) if W[n] != M[n]), None)
        if first != PINS['s2_first_defect'][h] or first != h + h2 - 1:
            ok = False
    checker.check('S2 subcritical zero window [0, h\'-2]; first defect '
                  'exactly at h + h\' - 1 (pins {4, 26, 148, 1538})', ok)

    ok = True
    tightness = False
    for h, q, h2 in SUP_RUNGS:
        cap = min(W_HORIZON, len(W))
        M = aligned_word(h, q, cap, sup=True)
        cumulative = [0]
        for n in range(cap):
            cumulative.append(cumulative[-1] + (W[n] != M[n]))
        grid = sorted({h2 // 2, h2 - 2, h2, 2 * h2, 4 * h2, 8 * h2, cap})
        for L in grid:
            if not 1 <= L <= cap:
                continue
            d = cumulative[L]
            if d * h * h2 > 2 * (L + 1) ** 2 + 4 * (L + 1) * h + 2 * h * h2:
                ok = False
        if h == 84:
            d = cumulative[26000]
            bound_num = 2 * 26001 ** 2 + 4 * 26001 * 84 + 2 * 84 * 485
            tightness = (d == PINS['s3_d26000']
                         and bound_num < 4 * d * 84 * 485)
    checker.check('S3 quadratic bound integer form on L grid, four rungs',
                  ok)
    checker.check('S3 tightness: d(26000) = 12983 at (84,53), bound '
                  'within factor 4', tightness)

    h, q, h2 = 84, 53, 485
    anti = aligned_word(h, q, h2 - 2, sup=False)   # wrong intercept sign
    d_anti = sum(1 for n in range(h2 - 2) if W[n] != anti[n])
    checker.check('S4 control: anti-aligned phase at (84,53) has defects '
                  'at linear rate (d h >= h\' - 2)', d_anti * h >= h2 - 2)

    M = aligned_word(h, q, 26000, sup=True)
    d26k = sum(1 for n in range(26000) if W[n] != M[n])
    checker.check('S5 control: the A = 1/4 bare-quadratic bound FAILS at '
                  '(84,53) L = 26000',
                  4 * d26k * h * h2 > 26001 ** 2)

    h, q, h2 = 19, 12, 65
    M = aligned_word(h, q, h2 - 2, sup=True)
    M[7] = 1 - M[7]
    defects = [n for n in range(h2 - 2) if W[n] != M[n]]
    checker.check('control: a flipped comparator letter at (19,12) breaks '
                  'the zero window (caught)', defects != [0])


def check_battery(checker):
    lo, hi = Fraction(665, 1054), Fraction(15601, 24727)
    worst = 0
    ambiguous_total = 0
    for h, q, h2 in [(19, 12, 65), (84, 53, 485)]:
        L = h2 - 2
        profile = aligned_word(h, q, h, sup=True)
        rotations = [profile[r:] + profile[:r] for r in range(h)]
        gammas = [Fraction(0), Fraction(1, 2), Fraction(1, 3),
                  Fraction(5, 8),
                  Fraction(h - q, h) - Fraction(1, 2 ** 20),
                  Fraction(h - q, h) + Fraction(1, 2 ** 20)]
        for g in gammas:
            letters, ambiguous = gamma_word(g, L, lo, hi)
            ambiguous_total += ambiguous
            best = min(sum(1 for n in range(L)
                           if letters[n] is not None
                           and letters[n] != rot[n % h])
                       for rot in rotations)
            worst = max(worst, best)
    checker.check('S6 battery: 12 cells, best-rotation defects <= 4, '
                  'zero ambiguous letters under the certified bracket',
                  worst <= PINS['s6_max_defects'] and ambiguous_total == 0)


def check_lemma_d(checker, ladder, quick):
    checker.check('D1 demand D q\' < 2^h at all 9 pairs, both signs',
                  all(abs(3 ** q1 - 2 ** h1) * q2 < 2 ** h1
                      for (h1, q1), (h2, q2) in zip(ladder, ladder[1:])))

    constants = {}
    ok = True
    for h, q in [(84, 53), (1054, 665)]:
        profile = aligned_word(h, q, h, sup=True)
        cs = rotation_constants(profile)
        spot = 1 if quick else h // 2
        if cs[spot] != word_constant(profile[spot:] + profile[:spot]):
            ok = False
        c_mid, c_max = cs[0], max(cs)
        argmax = cs.index(c_max)
        realizer_floor = Fraction(c_mid, 2 ** h - 3 ** q).__floor__()
        if (sum(profile) != q
                or c_mid.bit_length() != PINS['d2_c_mid_bits'][h]
                or c_max.bit_length() != PINS['d2_c_max_bits'][h]
                or argmax != PINS['d2_argmax_rotation'][h]
                or realizer_floor >= 0
                or realizer_floor != PINS['d2_realizer_floor'][h]):
            ok = False
        constants[h] = (c_mid, c_max)
    checker.check('D2 kill-rung constants: c_mid/c_max bit pins, argmax '
                  'rotation = previous convergent numerator, negative '
                  'realizer floors {-6144, -3664766}', ok)

    ok = True
    for h, q, h2 in SUP_RUNGS:
        profile = aligned_word(h, q, h, sup=True)
        crude = 2 ** (h - q) * 3 ** q
        for c in rotation_constants(profile):
            if not (c < crude and c.bit_length() <= 2 * h - q + 1):
                ok = False
    checker.check('D2 crude bound c_r < 2^{h-q} 3^q (bits <= 2h - q + 1) '
                  'for every rotation, all supercritical rungs', ok)

    ok = True
    for h, q, h2, q2, b0s in KILL_ROWS:
        D = 3 ** q - 2 ** h
        floor_log_q2 = q2.bit_length() - 1
        for b0 in b0s:
            for c in constants[h]:
                budget = max(h + b0 - floor_log_q2,
                             2 * h - q + 1) + 1
                if D * 2 ** b0 + c >= 2 ** budget:
                    ok = False
    checker.check('D3 demand budget bits(D 2^b0 + c) <= max(h + b0 - '
                  'floor(log2 q\'), 2h - q + 1) + 1 at all kill rows', ok)
    return constants


def check_theorem_l(checker, constants, quick):
    rows = 0
    ok = True
    for h, q, h2, q2, b0s in KILL_ROWS:
        D = 3 ** q - 2 ** h
        for b0 in b0s:
            for c in constants[h]:
                v = D * 2 ** b0 + c
                L = v.bit_length() + 2
                if not (L <= h2 - 2 and 2 ** (L - 1) > v):
                    ok = False
            rows += 1
    checker.check('L1 kill table: 14 rows in-window, kill fires, under '
                  'both c_mid (recorded) and c_max (repaired)',
                  ok and rows == 14)

    h, q, h2 = 1054, 665, 24727
    D = 3 ** q - 2 ** h
    c_max = constants[h][1]
    L_at = {b0: (D * 2 ** b0 + c_max).bit_length() + 2
            for b0 in (23683, 23684)}
    checker.check('L2 exact boundary: L(23683) = 24725 = h\' - 2 '
                  '(equality), L(23684) = 24726 exits (recorded 24728 '
                  'corrected)',
                  L_at == PINS['l2_boundary'] and L_at[23684] > h2 - 2)

    scales = set(range(1, 23684, 37 if quick else 1))
    scales.update(range(1, 101))
    scales.update(range(23600, 23684))
    scales.update(b0 for _h, _q, _h2, _q2, b0s in KILL_ROWS for b0 in b0s)
    shifted = {}
    t = D
    for b0 in range(1, 23684):
        t *= 2
        if b0 in scales:
            shifted[b0] = t
    ok = all((v + c_max).bit_length() + 2 <= h2 - 2
             for v in shifted.values())
    checker.check('L3 per-scale sweep at (1054,665) under c_max: every '
                  'checked b0 <= 23683 in-window '
                  f'({len(shifted)} scales, no monotonicity shortcut)', ok)


def main():
    arguments = evidence_parser(
        'Verify L441: the CF lock\'s partial closing theorem -- ladder '
        'spine, Lemma S zero windows and quadratic bound with controls, '
        'the (R-b) intercept battery, Lemma D with the kill-rung '
        'constant data, and Theorem L\'s kill table, exact boundary, '
        'and per-scale sweep.').parse_args()
    quick = arguments.quick
    checker = Checker()
    ladder = cf_ladder(10)
    check_spine(checker, ladder)
    W = mechanical_word(W_HORIZON)
    check_lemma_s(checker, W, quick)
    check_battery(checker)
    constants = check_lemma_d(checker, ladder, quick)
    check_theorem_l(checker, constants, quick)
    return checker.finish()


if __name__ == '__main__':
    sys.exit(main())
