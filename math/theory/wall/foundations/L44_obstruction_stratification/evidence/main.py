#!/usr/bin/env python3
"""Evidence for L44 (obstruction stratification).

What this checks
----------------
1. Affine pass and orbit identity (i)/(v), exact Fractions: for
   every golden-mean word up to the length bound and two initial
   points, the one-pass map is F_w(x) = (3^k x + A_w)/2^e with A_w
   matching the per-term formula sum 3^(k-k_j-1) 2^(e_j) over odd
   steps, and the step-by-step orbit satisfies
   x_p = M_p (x_0 + S_p/3) at every p with M_p = 3^(k_p)/2^(e_p)
   and S_p = sum over odd steps of 1/M_j (the 6^(D)-free exact form
   of the identity; M = 6^D is checked as integer comparisons in
   check 7).
2. Sign dichotomy and realization (i), EXHAUSTIVE over cyclically
   admissible golden-mean words with k >= 1 up to the length bound:
   x_w = A_w/(2^e - 3^k) has odd denominator, satisfies
   F_w(x_w) = x_w, its C-itinerary (2-adic parities of an
   odd-denominator rational) equals w^inf over two periods, and
   x_w < 0 iff 3^k > 2^e iff 6^k > 2^p (the D(w) > 0 form).
3. Germ closure (ii), EXHAUSTIVE over expanding golden-mean words
   up to the length bound: one of the suffixes "", "0", "010",
   "01010" yields a cyclically admissible expanding word (<= 5
   letters added) whose periodic point is negative and whose
   itinerary begins with w.
4. Block stratum (iii): the interleavings of m "10" and m "100"
   blocks give exactly binom(2m, m) DISTINCT negative periodic
   points at period 5m (m <= 4 by explicit enumeration), and the
   exponential-growth inequality binom(2m, m) (2m + 1) >= 4^m holds
   for all m <= 300.
5. Sturmian stratum (iv), exact Beatty floors (k(t) = floor(alpha t)
   maintained by integer power comparisons 6^k <= 2^t < 6^(k+1)):
   the prefix is golden-mean, gaps between 1s lie in {2, 3}, no
   factor 10101 occurs (the interior t <= 2 box is sharp), and
   EVERY window (s, t] has |D| < 1 in the exact integer form
   3^k < 6 * 2^e and 6 * 3^k > 2^e.
6. Marginal v=1 frequency (v)(D): the share f of gap-2 letters in
   the Sturmian prefix satisfies |f - log2(4/3)| < 1/64, certified
   by two-sided integer power comparisons (L45's depth-2 constant
   is attained at the word level).
7. Alphabet-box boundaries (v)(C), exact: W = 1 admits t = 5
   (81 <= 96) and rejects t = 6 (243 > 192), admits v = 4
   (32 <= 36) and rejects v = 5 (64 > 36); W = 2 admits t = 9 and
   rejects t = 10, admits v = 6 and rejects v = 7; the interior
   closed-factor box at W = 1 admits t = 2 (18 <= 24) and rejects
   t = 3 (54 > 48).
8. Crash witness (v)(C): (100)^inf has every window D <= 1 - alpha
   (exact form 3^(k-1) <= 2^e over a full sweep), prefix
   multiplier (3/4)^m below 6^(-20) by m = 230 (exact:
   3^230 * 6^20 < 2^460), valuation identically 2, and it is
   realized by n_0 = 1 (the trivial cycle's itinerary).
9. Cylinder tightness (iii), EXHAUSTIVE at the depth bound: for
   every golden-mean word of length d, exactly one residue class
   mod 2^(E+1) (E = zeros among the first d - 1 letters) realizes
   it as an itinerary prefix.
10. Shadow integer (iv)/(v), congruence-lifted fresh: the smallest
    positive integer following s(alpha) to the depth bound is
    derived from the per-step congruences
    n == (s_j 2^(e_j) - rho_j) 3^(-k_j) mod 2^(e_j + 1), then
    verified by direct simulation, with the W = 1 envelopes
    (n + k_p/3)/6 <= x_p <= 6 (n + k_p/3) exact at every step.

Exact integer and Fraction arithmetic only; no floats.
Deterministic. Exit 0 iff all checks pass.

Runtime: ~0.2 s (--quick: words <= 12, Sturmian L = 300, cylinders
d = 8, shadow depth 120), ~1 s (default = full: words <= 18 for
the dichotomy and closure, Sturmian L = 800, cylinders d = 10,
shadow depth 220).
"""

import sys
from fractions import Fraction
from math import comb

from tools import Checker, collatz_c, evidence_parser


def gm_words(length, prefix=()):
    """All golden-mean words of exactly the given length."""
    words = [prefix]
    for _ in range(length - len(prefix)):
        words = [w + (a,) for w in words
                 if not w or True
                 for a in (0, 1) if not (w and w[-1] == 1 and a == 1)]
    return words


def word_counts(w):
    k = sum(w)
    return k, len(w) - k


def pass_data(w):
    """A_w by the forward recursion: one w-pass is
    x -> (3^k x + A)/2^e."""
    k = e = a = 0
    for symbol in w:
        if symbol:
            a = 3 * a + 2**e
            k += 1
        else:
            e += 1
    return k, e, a


def a_per_term(w):
    """A_w by the per-term formula sum 3^(k-k_j-1) 2^(e_j)."""
    k = sum(w)
    kj = ej = 0
    total = 0
    for symbol in w:
        if symbol:
            total += 3 ** (k - kj - 1) * 2**ej
            kj += 1
        else:
            ej += 1
    return total


def cyclically_admissible(w):
    return 1 in w and not any(
        w[i] == 1 and w[(i + 1) % len(w)] == 1 for i in range(len(w)))


def rational_itinerary(x, steps):
    """C-itinerary of an odd-denominator rational (2-adic parity =
    numerator parity)."""
    word = []
    for _ in range(steps):
        parity = x.numerator % 2
        word.append(parity)
        x = 3 * x + 1 if parity else x / 2
    return tuple(word)


# ------------------------------------------------------------ checks

def check_affine_and_orbit_identity(checker, len_max):
    ok = True
    starts = (Fraction(5), Fraction(7, 3))
    words = [w for L in range(1, len_max + 1) for w in gm_words(L)]
    for w in words:
        k, e, a = pass_data(w)
        ok = ok and a == a_per_term(w)
        for x0 in starts:
            # one-pass affine map vs direct iteration
            x = x0
            kp = ep = 0
            m = Fraction(1)
            s = Fraction(0)
            for symbol in w:
                # orbit identity at every prefix p
                ok = ok and x == m * (x0 + s / 3)
                if symbol:
                    s += 1 / m
                    x = 3 * x + 1
                    kp += 1
                else:
                    x = x / 2
                    ep += 1
                m = Fraction(3**kp, 2**ep)
            ok = ok and x == m * (x0 + s / 3)
            ok = ok and x == Fraction(3**k * x0.numerator
                                      + a * x0.denominator,
                                      x0.denominator) / 2**e
        if not ok:
            break
    checker.check(
        f'(i)/(v) affine pass A_w recursion == per-term formula and orbit '
        f'identity x_p = M_p (x_0 + S_p/3) exact at every step; all '
        f'golden-mean words of length <= {len_max}, two initial points', ok)


def check_sign_dichotomy(checker, len_max):
    ok = True
    count = expanding = 0
    for L in range(1, len_max + 1):
        for w in gm_words(L):
            if not cyclically_admissible(w):
                continue
            count += 1
            k, e, a = pass_data(w)
            den = 2**e - 3**k
            ok = ok and den % 2 == 1  # odd denominator: x_w in Z_2
            x = Fraction(a, den)
            ok = ok and 3**k * x + a == x * 2**e  # F_w(x) = x
            ok = ok and rational_itinerary(x, 2 * L) == w + w
            exp = 3**k > 2**e
            expanding += exp
            ok = ok and (x < 0) == exp
            ok = ok and exp == (6**k > 2**L)  # D(w) > 0 form
            ok = ok and 3**k != 2**e
        if not ok:
            break
    checker.check(
        f'(i) sign dichotomy + realization, exhaustive over {count} '
        f'cyclically admissible golden-mean words (k >= 1, length <= '
        f'{len_max}, {expanding} expanding): odd denominator, fixed point, '
        f'itinerary = w^inf, sign iff expanding iff 6^k > 2^p', ok)


SUFFIXES = ((), (0,), (0, 1, 0), (0, 1, 0, 1, 0))


def check_germ_closure(checker, len_max):
    ok = True
    count = 0
    for L in range(1, len_max + 1):
        for w in gm_words(L):
            k, e, _ = pass_data(w)
            if k == 0 or 3**k <= 2**e:
                continue
            count += 1
            closed = None
            for suffix in SUFFIXES:
                cand = w + suffix
                ck, ce, _ = pass_data(cand)
                if cyclically_admissible(cand) and 3**ck > 2**ce:
                    closed = cand
                    break
            ok = ok and closed is not None and len(closed) <= L + 5
            if closed is None:
                break
            ck, ce, ca = pass_data(closed)
            x = Fraction(ca, 2**ce - 3**ck)
            ok = ok and x < 0
            ok = ok and rational_itinerary(x, L) == w
        if not ok:
            break
    checker.check(
        f'(ii) germ closure: all {count} expanding golden-mean words of '
        f'length <= {len_max} close within 5 letters to a negative '
        f'rational periodic point whose itinerary begins with w', ok)


def check_block_stratum(checker):
    ok = True
    for m in range(1, 5):
        points = set()
        # enumerate interleavings of m "10" blocks and m "100" blocks
        def build(word, tens, hundreds):
            if tens == 0 and hundreds == 0:
                k, e, a = pass_data(word)
                points.add(Fraction(a, 2**e - 3**k))
                return
            if tens:
                build(word + (1, 0), tens - 1, hundreds)
            if hundreds:
                build(word + (1, 0, 0), tens, hundreds - 1)
        build((), m, m)
        ok = ok and len(points) == comb(2 * m, m)
        ok = ok and all(x < 0 for x in points)
    ok = ok and all(comb(2 * m, m) * (2 * m + 1) >= 4**m
                    for m in range(1, 301))
    checker.check(
        '(iii) block stratum: binom(2m, m) distinct negative periodic '
        'points at period 5m for m <= 4 by enumeration; '
        'binom(2m, m)(2m + 1) >= 4^m for m <= 300', ok)


def sturmian_prefix(length):
    """s_j = floor((j+1) alpha) - floor(j alpha) for
    alpha = log2/log6, by exact power comparisons: k(t) =
    floor(t alpha) is the unique k with 6^k <= 2^t < 6^(k+1)."""
    word = []
    k = 0
    pow6_next = 6  # 6^(k+1)
    pow2 = 1       # 2^t
    for _ in range(length):
        pow2 *= 2
        if pow6_next <= pow2:
            word.append(1)
            k += 1
            pow6_next *= 6
        else:
            word.append(0)
    return word


def check_sturmian(checker, length):
    s = sturmian_prefix(length)
    ok = all(not (s[i] and s[i + 1]) for i in range(length - 1))
    # gaps between consecutive 1s lie in {2, 3}; no factor 10101
    ones = [i for i, b in enumerate(s) if b]
    gaps = [b - a for a, b in zip(ones, ones[1:])]
    ok = ok and set(gaps) <= {2, 3}
    ok = ok and not any(gaps[i] == 2 and gaps[i + 1] == 2
                        for i in range(len(gaps) - 1))
    # all-window |D| < 1: 3^k < 6 * 2^e and 6 * 3^k > 2^e
    pow3 = [3**i for i in range(length + 1)]
    pow2 = [2**i for i in range(length + 1)]
    prefix_k = [0]
    for b in s:
        prefix_k.append(prefix_k[-1] + b)
    for t in range(1, length + 1):
        for u in range(t):
            k = prefix_k[t] - prefix_k[u]
            e = (t - u) - k
            if not (pow3[k] < 6 * pow2[e] and 6 * pow3[k] > pow2[e]):
                ok = False
                break
        if not ok:
            break
    checker.check(
        f'(iv) Sturmian prefix L = {length}: golden-mean, gaps in '
        f'{{2, 3}}, no factor 10101 (interior t <= 2 sharp), every window '
        f'|D| < 1 by exact integer power comparisons', ok)
    return s


def check_v1_frequency(checker, s):
    ones = [i for i, b in enumerate(s) if b]
    gaps = [b - a for a, b in zip(ones, ones[1:])]
    two_count = sum(1 for g in gaps if g == 2)
    f = Fraction(two_count, len(gaps))
    # |f - log2(4/3)| < 1/64, i.e. log2(3) in (2 - f - 1/64, 2 - f + 1/64):
    # for rational r = a/b: log2(3) < r iff 3^b < 2^a (b > 0)
    def log2_3_less_than(r):
        return 3**r.denominator < 2**r.numerator
    ok = log2_3_less_than(2 - f + Fraction(1, 64))
    ok = ok and not log2_3_less_than(2 - f - Fraction(1, 64))
    checker.check(
        f'(v)(D) marginal v=1 share f = {f} within 1/64 of log2(4/3), '
        f'two-sided integer power certificate — L45\'s depth-2 constant '
        f'attained at the word level', ok)


def check_alphabet_boxes(checker):
    # open-factor t-box: (3/2)^(t-1) <= 6^W  iff  3^(t-1) <= 6^W 2^(t-1)
    ok = 3**4 <= 6 * 2**4 and 3**5 > 6 * 2**5              # W=1: t=5 in, 6 out
    ok = ok and 3**8 <= 36 * 2**8 and 3**9 > 36 * 2**9     # W=2: t=9 in, 10 out
    # v-box: 2^(v+1) <= 6^(W+1)
    ok = ok and 2**5 <= 36 and 2**6 > 36                   # W=1: v=4 in, 5 out
    ok = ok and 2**7 <= 216 and 2**8 > 216                 # W=2: v=6 in, 7 out
    # interior closed-factor box at W=1: 2 * 3^t <= 6 * 2^t
    ok = ok and 2 * 3**2 <= 6 * 2**2 and 2 * 3**3 > 6 * 2**3
    checker.check(
        '(v)(C) alphabet boxes exact: W=1 t<=5 (81<=96, 243>192) v<=4 '
        '(32<=36, 64>36); W=2 t<=9, v<=6; interior W=1 t<=2 (18<=24, '
        '54>48)', ok)


def check_crash_witness(checker, sweep):
    w = (1, 0, 0) * sweep
    prefix_k = [0]
    for b in w:
        prefix_k.append(prefix_k[-1] + b)
    # every window D <= 1 - alpha, exact form 3^(k-1) <= 2^e
    ok = True
    for t in range(1, len(w) + 1):
        for u in range(t):
            k = prefix_k[t] - prefix_k[u]
            e = (t - u) - k
            if k >= 1 and not 3 ** (k - 1) <= 2**e:
                ok = False
                break
        if not ok:
            break
    # prefix multiplier (3/4)^m below 6^-20 by m = 230
    ok = ok and 3**230 * 6**20 < 2**460
    # v identically 2; realized by n_0 = 1
    n, word = 1, []
    for _ in range(60):
        word.append(n % 2)
        n = collatz_c(n)
    ok = ok and word == [1, 0, 0] * 20
    checker.check(
        f'(v)(C) crash witness (100)^inf: window D <= 1 - alpha exact '
        f'over {sweep} blocks, prefix multiplier < 6^-20 by m = 230 '
        f'(3^230 6^20 < 2^460), v = 2 identically, realized by n_0 = 1', ok)


def check_cylinder_tightness(checker, depth):
    ok = True
    words = gm_words(depth)
    for w in words:
        zeros = depth - 1 - sum(w[:depth - 1])
        modulus = 2 ** (zeros + 1)
        matches = 0
        for r in range(1, modulus + 1):
            n = r
            good = True
            for symbol in w:
                if n % 2 != symbol:
                    good = False
                    break
                n = collatz_c(n)
            matches += good
        ok = ok and matches == 1
    checker.check(
        f'(iii) cylinder tightness: every golden-mean word of length '
        f'{depth} ({len(words)} words) is realized by exactly one residue '
        f'class mod 2^(E+1), E = zeros among the first {depth - 1} '
        f'letters', ok)


def check_shadow_integer(checker, s, depth):
    # congruence lift: n == (s_j 2^(e_j) - rho_j) 3^(-k_j) mod 2^(e_j+1)
    word = s[:depth]
    k = e = rho = 0
    n_res, modulus = 0, 1
    ok = True
    for symbol in word:
        step_mod = 2 ** (e + 1)
        inv = pow(3**k, -1, step_mod)
        target = ((symbol * 2**e - rho) * inv) % step_mod
        if step_mod > modulus:
            # refine: keep the lift of n_res that matches target
            ok = ok and target % modulus == n_res
            n_res, modulus = target, step_mod
        else:
            ok = ok and n_res % step_mod == target
        if symbol:
            rho = 3 * rho + 2**e
            k += 1
        else:
            e += 1
    n0 = n_res if n_res else modulus
    # verify by direct simulation, with the W = 1 envelopes
    x, kp = n0, 0
    for symbol in word:
        ok = ok and x % 2 == symbol
        base = Fraction(n0) + Fraction(kp, 3)
        ok = ok and base / 6 <= x <= 6 * base
        if symbol:
            kp += 1
        x = collatz_c(x)
    checker.check(
        f'(iv)/(v) shadow integer: congruence-lifted smallest positive '
        f'integer ({len(str(n0))} digits) follows s(alpha) to depth '
        f'{depth}; W = 1 envelopes (n + k/3)/6 <= x_p <= 6 (n + k/3) '
        f'exact at every step', ok)


def main():
    arguments = evidence_parser(
        'Verify L44 (obstruction stratification): the affine and orbit '
        'identities, the sign dichotomy and germ closure exhaustively, '
        'the block stratum count, the exact Sturmian window sweep with '
        'the v=1 frequency bracket, the alphabet boxes, the crash '
        'witness, cylinder tightness, and the congruence-lifted shadow '
        'integer in its linear envelopes.').parse_args()
    checker = Checker()
    quick = arguments.quick
    check_affine_and_orbit_identity(checker, 8 if quick else 10)
    check_sign_dichotomy(checker, 12 if quick else 18)
    check_germ_closure(checker, 12 if quick else 18)
    check_block_stratum(checker)
    s = check_sturmian(checker, 300 if quick else 800)
    check_v1_frequency(checker, s)
    check_alphabet_boxes(checker)
    check_crash_witness(checker, 60 if quick else 200)
    check_cylinder_tightness(checker, 8 if quick else 10)
    check_shadow_integer(checker, s, 120 if quick else 220)
    return checker.finish()


if __name__ == '__main__':
    sys.exit(main())
