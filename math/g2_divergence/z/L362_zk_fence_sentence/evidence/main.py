#!/usr/bin/env python3
"""Evidence for L362 (ZK+-: the G2'-Z fence sentence).

What this checks (the minus side and the word combinatorics are the
machine-checkable content; the plus side rides the supplier pin L346
and is not machine-checkable here):

1. CONJUGATION (Lemma M1): -T(y) = T'(-y) and parity(-y) = parity(y)
   for every seed y in -1..-1000 (quick) / -1..-4000 (full), with
   T(x) = (3x+1)/2 odd, x/2 even and T'(z) = (3z-1)/2 odd, z/2 even.
2. SIGN DATUM (Lemma M2): for ALL 0/1 words u of length 12 (4096
   words, both modes) and both signs c in {+1, -1}, the formal
   affine composition of the step maps v -> (3v+c)/2 (letter 1) and
   v -> v/2 (letter 0) along u equals v -> (3^o v + c B(u))/2^n with
   B(u) >= 0 from the +1 recurrence B_{i+1} = 3 B_i + 2^i (letter 1)
   / B_i (letter 0) -- exact integer coefficient identity, so the
   c-linearity A_c(u) = c A(u) and the twin's nonpositive constant
   are verified formally, not on samples.
3. WORD GENERATION + PREFIX INEQUALITY (Lemma M3): W_gamma prefixes
   are generated EXACTLY at seven rational intercepts gamma = g/p in
   {0, 1/2, 1/3, 2/5, 5/8, 7/12, 99/100} by maintained integer power
   compares (letter 1 at step n+1 iff 2^((n+1)p) 3^g >= 3^((o+1)p);
   no floats, no decimal guards); along the way the mechanical
   bracket n beta + gamma - 1 < o_n <= n beta + gamma and the cap
   inequality 3^(o_n) < 3 * 2^n are checked in exact big integers at
   every n, to n = 1000 (quick) / 4000 (full; 99/100 capped at 1000
   both modes -- its power compares carry p = 100).
4. TWIN CAP (the theorem's engine): at each of the seven intercepts,
   the minimal positive twin realizer z of the k-letter prefix
   (k = 400 quick / 800 full) is constructed by bit-forcing (unique
   residue mod 2^k), its T'-orbit is re-run and checked to follow
   the prefix parity-exactly, every orbit value lies in [1, 3z - 1]
   (the cap z_n < 3z), and each z_n equals the affine prediction
   (3^(o_n) z - B_n)/2^n -- welding Lemmas M2/M3 to the dynamics.
   The extremal ratio pin: floor(10^4 * max_n z_n / z) = 29658,
   attained at gamma = 99/100 and stable from k = 400 to k = 800
   (reproduced fresh here in exact arithmetic; the same constant is
   the recorded author-time pin).
5. BOUNDARY DISCREPANCY (D1, the corollary's input): at the
   boundary intercepts gamma = {-n0 beta}, n0 = 0..12, the upper and
   lower LETTER codings on n = 0..59 differ at exactly the two
   adjacent positions {n0 - 1, n0} (exactly {0} for n0 = 0) --
   computed via the integer-shift identity floor(n beta + gamma) =
   c0 + floor((n - n0) beta) with exact floor(m beta) from power
   compares, negative m included.
6. ZERO-ORBIT DENSITY + APERIODICITY GUARD: the zero word 0^inf has
   prefix ones-count 0 while o_n >= 1 for all n >= 2 at every tested
   intercept (density 0 != beta pinned at prefix level); no period
   p <= 40 with preperiod <= 100 persists through the first 2000
   letters of W_0 (the P1 content, prefix-level guard).
7. NEGATIVE CONTROLS: the wrong twin map (3z+1)/2 breaks the
   conjugation identity (detected); the wrong discrepancy pattern
   {n0, n0 + 1} fails D1 (detected); flipping one letter of a
   realizer's target prefix breaks the parity match (detected).

Exact integer arithmetic only; no floats anywhere. Deterministic.
Exit 0 iff all checks pass.

Runtime: ~0.2 s (--quick), ~0.4 s (full; the cost is the k = 800
realizer orbits and the n = 4000 power-compare sweeps).
"""

import sys

from tools import Checker, evidence_parser

INTERCEPTS = [(0, 1), (1, 2), (1, 3), (2, 5), (5, 8), (7, 12), (99, 100)]
RATIO_PIN_FLOOR4 = 29658  # floor(1e4 * max z_n / z), attained at 99/100


# ------------------------------------------------------------- maps

def t_plus(x):
    return (3 * x + 1) // 2 if x & 1 else x // 2


def t_twin(z):
    return (3 * z - 1) // 2 if z & 1 else z // 2


def t_twin_wrong(z):
    return (3 * z + 1) // 2 if z & 1 else z // 2


# ------------------------------------------- exact word generation

def word_prefix(k, g, p):
    """First k letters of W_{g/p} plus ones-counts, exact.

    letter(n+1) = 1 iff floor((n+1) beta + g/p) = o + 1, i.e. iff
    2^((n+1)p) 3^g >= 3^((o+1)p); maintained multiplicatively.
    """
    letters, ones = [], [0]
    lhs = 3 ** g          # 2^(np) 3^g at n = 0
    rhs = 3 ** p          # 3^((o+1)p) at o = 0
    pow3p = 3 ** p
    o = 0
    for _ in range(k):
        lhs <<= p
        if lhs >= rhs:
            o += 1
            rhs *= pow3p
            letters.append(1)
        else:
            letters.append(0)
        ones.append(o)
    return letters, ones


def floor_beta_small(m):
    """floor(m beta) for a small integer m (either sign), exact."""
    if m == 0:
        return 0
    if m > 0:
        o = 0
        while 3 ** (o + 1) <= 2 ** m:
            o += 1
        return o
    return -(floor_beta_small(-m) + 1)  # beta irrational, m != 0


# ------------------------------------------------- affine composition

def affine_along(word, c):
    """Compose the T_c step maps along `word`: returns (P, Q, n) with
    composite v -> (P v + Q)/2^n, exact integers."""
    P, Q, n = 1, 0, 0
    for letter in word:
        if letter:
            P, Q = 3 * P, 3 * Q + c * (1 << n)
        n += 1
    return P, Q, n


def b_recurrence(word):
    """B(u) from the +1 recurrence of Lemma M2."""
    B = 0
    for i, letter in enumerate(word):
        if letter:
            B = 3 * B + (1 << i)
    return B


# ------------------------------------------------------ twin realizer

def min_realizer(letters):
    """Minimal positive z whose T'-orbit follows `letters` parity-
    exactly: the unique residue mod 2^k, by bit forcing."""
    k = len(letters)
    r = 0
    vals = [0]
    for i in range(k):
        while len(vals) <= i:
            vals.append(t_twin(vals[-1]))
        if vals[i] & 1 != letters[i]:
            r += 1 << i
            vals = [r]
            for _ in range(i + 1):
                vals.append(t_twin(vals[-1]))
    if r == 0:
        r = 1 << k
    vals = [r]
    for _ in range(k):
        vals.append(t_twin(vals[-1]))
    return r, vals


# ------------------------------------------------------------ checks

def check_conjugation(checker, seed_floor):
    ok = all(-t_plus(y) == t_twin(-y) and ((-y) & 1) == (y & 1)
             for y in range(-1, seed_floor - 1, -1))
    checker.check('M1: -T(y) = T\'(-y) with parity preserved, seeds '
                  '-1..%d' % seed_floor, ok)


def check_sign_datum(checker):
    length = 12
    ok_all = True
    for bits in range(1 << length):
        word = [(bits >> i) & 1 for i in range(length)]
        B = b_recurrence(word)
        o = sum(word)
        if B < 0:
            ok_all = False
            break
        for c in (1, -1):
            P, Q, n = affine_along(word, c)
            if not (P == 3 ** o and Q == c * B and n == length):
                ok_all = False
                break
        if not ok_all:
            break
    checker.check('M2: formal affine composition = (3^o v + c B(u))/2^n '
                  'with B(u) >= 0, all 4096 words of length 12, both '
                  'signs', ok_all)


def check_words_and_cap(checker, n_cap):
    """The mechanical bracket 3^(o p) <= 2^(np) 3^g < 3^((o+1) p) and
    the cap 3^(o_n) < 3*2^n, maintained powers, exact."""
    for g, p in INTERCEPTS:
        n_here = min(n_cap, 1000) if p == 100 else n_cap
        letters, ones = word_prefix(n_here, g, p)
        lhs = 3 ** g                      # 2^(np) 3^g
        pow3o_p = 1                       # 3^(o_n p)
        pow3p = 3 ** p
        pow3 = 1                          # 3^(o_n)
        ok = True
        for n in range(1, n_here + 1):
            lhs <<= p
            if letters[n - 1]:
                pow3o_p *= pow3p
                pow3 *= 3
            if pow3o_p > lhs or lhs >= pow3o_p * pow3p:
                ok = False
                break
            if pow3 >= 3 * (1 << n):
                ok = False
                break
        checker.check('M3 bracket + cap (maintained powers), gamma = '
                      '%d/%d, n <= %d' % (g, p, n_here), ok)
        checker.check('ones-count o_2 >= 1 (zero-word density pin), '
                      'gamma = %d/%d' % (g, p), ones[2] >= 1)


def check_twin_cap(checker, k):
    best_num, best_den = 0, 1
    for g, p in INTERCEPTS:
        letters, _ = word_prefix(k, g, p)
        z, vals = min_realizer(letters)
        parity_ok = all(vals[i] & 1 == letters[i] for i in range(k))
        cap_ok = all(1 <= v < 3 * z for v in vals)
        # affine weld: z_n = (3^(o_n) z - B_n)/2^n at every n
        B, pow3, weld_ok = 0, 1, True
        for n in range(1, k + 1):
            if letters[n - 1]:
                B = 3 * B + (1 << (n - 1))
                pow3 *= 3
            num = pow3 * z - B
            if num != vals[n] << n:
                weld_ok = False
                break
        checker.check('twin cap: minimal realizer at gamma = %d/%d, '
                      'k = %d follows the prefix, stays in [1, 3z), '
                      'matches the affine form' % (g, p, k),
                      parity_ok and cap_ok and weld_ok)
        mx = max(vals)
        if mx * best_den > best_num * z:
            best_num, best_den = mx, z
    checker.check('extremal ratio pin: floor(1e4 max z_n / z) = %d '
                  '(attained at 99/100)' % RATIO_PIN_FLOOR4,
                  (best_num * 10 ** 4) // best_den == RATIO_PIN_FLOOR4)


def d1_pattern(n0, n_range):
    """Discrepancy positions between lower/upper letter codings at
    the boundary intercept gamma = {-n0 beta}."""
    def lower(n):
        return floor_beta_small(n + 1 - n0) - floor_beta_small(n - n0)

    def upper(n):
        def ceil_beta(m):
            return 0 if m == 0 else floor_beta_small(m) + 1
        return ceil_beta(n + 1 - n0) - ceil_beta(n - n0)

    return [n for n in range(n_range) if lower(n) != upper(n)]


def check_boundary_discrepancy(checker):
    ok = True
    for n0 in range(13):
        expected = [0] if n0 == 0 else [n0 - 1, n0]
        if d1_pattern(n0, 60) != expected:
            ok = False
            break
    checker.check('D1: boundary intercepts n0 = 0..12 give letter '
                  'discrepancy exactly {n0-1, n0} ({0} for n0 = 0)', ok)


def check_aperiodicity_guard(checker):
    letters, _ = word_prefix(2000, 0, 1)
    aperiodic = True
    for period in range(1, 41):
        if all(letters[n] == letters[n + period]
               for n in range(100, 2000 - period)):
            aperiodic = False
            break
    checker.check('P1 guard: no period <= 40 with preperiod <= 100 in '
                  'the first 2000 letters of W_0', aperiodic)


def check_negative_controls(checker):
    wrong_conj = any(-t_plus(y) != t_twin_wrong(-y)
                     for y in range(-1, -50, -1))
    checker.check('control: the wrong twin map (3z+1)/2 breaks the '
                  'conjugation identity (detected)', wrong_conj)
    wrong_d1 = any(d1_pattern(n0, 60) != [n0, n0 + 1]
                   for n0 in range(1, 13))
    checker.check('control: the wrong discrepancy pattern {n0, n0+1} '
                  'fails D1 (detected)', wrong_d1)
    letters, _ = word_prefix(60, 1, 3)
    _, vals = min_realizer(letters)
    flipped = list(letters)
    flipped[30] ^= 1
    broken = any(vals[i] & 1 != flipped[i] for i in range(60))
    checker.check('control: flipping one target letter breaks the '
                  'realizer parity match (detected)', broken)


def main():
    arguments = evidence_parser(
        'Verify L362 (ZK+- fence sentence): the twin conjugation, the '
        'affine sign datum, exact mechanical-word generation with the '
        'prefix/cap inequalities, minimal twin realizers with the 3z '
        'cap and ratio pin, the D1 boundary discrepancy, and negative '
        'controls.').parse_args()
    checker = Checker()
    quick = arguments.quick
    check_conjugation(checker, -1000 if quick else -4000)
    check_sign_datum(checker)
    check_words_and_cap(checker, 1000 if quick else 4000)
    check_twin_cap(checker, 400 if quick else 800)
    check_boundary_discrepancy(checker)
    check_aperiodicity_guard(checker)
    check_negative_controls(checker)
    return checker.finish()


if __name__ == '__main__':
    sys.exit(main())
