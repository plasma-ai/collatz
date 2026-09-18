#!/usr/bin/env python3
"""Evidence for L32 (class-A statistics).

What this checks
----------------
1. Fact 0 certificates, exact integers/Fractions only: 3^200 < 2^317
   (log2(3) < 317/200, which also gives log2(3/2) < 117/200); e > 2
   by series lower bound 8/3; e <= 271828183/10^8 by the S_12 +
   factorial-tail sandwich; e^4 < 64 from that upper bound.
2. Contraction-rate arithmetic of Fact 1: (11/20)(317/200)
   = 3487/4000 and 513 * 8 = 4104 > 4000, so
   log2(lambda) < -513/4000 < -1/8.
3. Fact 2's conclusion certified directly: with
   X = 100501253 >= 10^8 e^(1/200) (the e^(1/200) upper bound
   certified by a 5-term series + geometric tail, all Fractions),
   the exact binomial count #heavy(k) = sum_{a >= ceil(11k/20)}
   C(k, a) satisfies #heavy(k) * X^k <= 2^k * 10^(8k) for every
   k <= 80 (--quick) / 400 (default) -- i.e.
   #heavy(k) <= 2^k exp(-k/200) by exact integers.
4. Part (ii) thresholds: N1 strictness 11 * 73 = 803 > 800; the N2
   instance at C1 = 1: (4(j+1))^4000 <= 2^(1121 j) holds at j = 24
   (so N2 = 2^24 works) and fails at j = 23 (threshold located, not
   just bounded).
5. Genuine-T membership spot checks (T(n) = n/2 even, (3n+1)/2 odd,
   s = id, pi = parity): Ax1 exact; Ax2 error 0 on even, exactly 1/2
   on odd; Ax3 by direct orbit computation of every depth-k word
   count at k <= 8: |2^k count(w, N) - N| <= 2^k (each word within 1
   of N 2^-k -- far inside C2 = 3), and each word's realizers form
   one residue class mod 2^k matching tools' class_word (Terras
   bijection cross-check).

Exact integer/Fraction arithmetic only; no floats. Deterministic.
Exit 0 iff all checks pass.

Runtime: ~0.1 s (--quick), ~0.4 s (default = full; the cost is the
k <= 400 exact-integer heavy-count sweep and the N = 2^16 direct
word-count pass).
"""

import sys
from fractions import Fraction
from math import comb, factorial

from tools import Checker, class_word, collatz_c as collatz_t, evidence_parser, parity_word


# ------------------------------------------------------- e enclosures

def e_bounds():
    """Certified rational bounds: lo < e < hi, by S_12 plus the
    factorial tail sum_{k>=13} 1/k! <= 1/(12! * 12)."""
    s12 = sum(Fraction(1, factorial(k)) for k in range(13))
    return s12, s12 + Fraction(1, factorial(12) * 12)


def exp_1_200_upper():
    """Certified rational upper bound on e^(1/200): 5-term series
    plus geometric tail x^5 / (5! (1 - x)) at x = 1/200."""
    x = Fraction(1, 200)
    s = sum(x ** j / factorial(j) for j in range(5))
    return s + x ** 5 / (120 * (1 - x))


# --------------------------------------------------------- heavy words

def heavy_count(k):
    """#{w in {0,1}^k : #1s >= (11/20) k}, exact."""
    threshold = -((-11 * k) // 20)  # ceil(11k/20)
    return sum(comb(k, a) for a in range(threshold, k + 1))


# ----------------------------------------------------- genuine T words

def word_counts(N, k):
    """count(w, N) for every w in {0,1}^k by direct orbit
    computation under the shortcut map T, plus the residue classes
    realizing each word."""
    counts = {}
    residues = {}
    for x in range(1, N + 1):
        w = []
        m = x
        for _ in range(k):
            w.append(m % 2)
            m = collatz_t(m)
        w = tuple(w)
        counts[w] = counts.get(w, 0) + 1
        residues.setdefault(w, set()).add(x % (2 ** k))
    return counts, residues


# --------------------------------------------------------------- main

def main():
    arguments = evidence_parser(
        'Verify the load-bearing computations of L32 (class-A '
        'statistics): Fact 0 certificates, the contraction rate, the '
        'heavy-word bound by exact integers, the part (ii) '
        'thresholds, and genuine-T membership.').parse_args()
    checker = Checker()

    # -- leg 1: Fact 0 certificates
    checker.check('3^200 < 2^317 (Fact 0a)', 3 ** 200 < 2 ** 317)
    checker.check('(3/2)^200 < 2^117 (log2(3/2) < 117/200, same certificate)',
                  3 ** 200 < 2 ** 117 * 2 ** 200)
    e_lo, e_hi = e_bounds()
    checker.check('e > 2 via series lower bound (Fact 0b)',
                  e_lo > 2 and e_lo >= Fraction(8, 3))
    checker.check('e <= 271828183/10^8 via S_12 + tail (Fact 0c input)',
                  e_hi <= Fraction(271828183, 10 ** 8))
    checker.check('e^4 < 64 (Fact 0c)',
                  271828183 ** 4 < 64 * 10 ** 32)

    # -- leg 2: Fact 1 contraction arithmetic
    checker.check('(11/20)(317/200) = 3487/4000',
                  Fraction(11, 20) * Fraction(317, 200) == Fraction(3487, 4000))
    checker.check('513/4000 > 1/8 (513 * 8 = 4104 > 4000)',
                  513 * 8 == 4104 and 4104 > 4000)

    # -- leg 3: heavy-word bound, exact integers
    x_upper = exp_1_200_upper()
    checker.check('e^(1/200) <= 100501253/10^8 (series + geometric tail)',
                  x_upper <= Fraction(100501253, 10 ** 8))
    k_max = 80 if arguments.quick else 400
    X = 100501253
    ok = all(heavy_count(k) * X ** k <= 2 ** k * 10 ** (8 * k)
             for k in range(1, k_max + 1))
    checker.check(f'#heavy(k) <= 2^k exp(-k/200) certified for k <= {k_max}',
                  ok)
    checker.check('heavy-count control: bound within a small constant '
                  'factor (actual mass > 1/3 of cap at k = 40)',
                  heavy_count(40) * X ** 40 * 3 > 2 ** 40 * 10 ** 320)

    # -- leg 4: part (ii) thresholds
    checker.check('N1 strictness: 11 * 73 = 803 > 800', 11 * 73 > 800)
    checker.check('N2 instance (C1 = 1): (4 * 25)^4000 <= 2^(1121 * 24)',
                  (4 * 25) ** 4000 <= 2 ** (1121 * 24))
    checker.check('N2 threshold control: j = 23 fails',
                  not (4 * 24) ** 4000 <= 2 ** (1121 * 23))

    # -- leg 5: genuine-T membership (s = id, pi = parity)
    #    Ax1 is exact by construction (count(N) = N); Ax2 exact check.
    checker.check('Ax2: even steps exact, odd steps error exactly 1/2',
                  all(collatz_t(n) * 2 == n if n % 2 == 0
                      else abs(Fraction(collatz_t(n)) - Fraction(3 * n, 2))
                      == Fraction(1, 2)
                      for n in range(1, 10 ** 3 if arguments.quick
                                     else 10 ** 5)))
    N = 2 ** 12 if arguments.quick else 2 ** 16
    k_depth = 6 if arguments.quick else 8
    counts, residues = word_counts(N, k_depth)
    checker.check(f'Ax3 at k = {k_depth}, N = {N}: all 2^k words occur',
                  len(counts) == 2 ** k_depth)
    checker.check('Ax3: every word count within 1 of N 2^-k '
                  '(inside C2 = 3)',
                  all(abs(2 ** k_depth * c - N) <= 2 ** k_depth
                      for c in counts.values()))
    checker.check('Terras bijection: each word realized by exactly one '
                  'residue class mod 2^k, matching class_word',
                  all(len(rs) == 1 and
                      parity_word(next(iter(rs)) + (2 ** k_depth
                                  if next(iter(rs)) == 0 else 0), k_depth)
                      == w and
                      class_word(next(iter(rs)), k_depth) == w
                      for w, rs in residues.items()))

    return checker.finish()


if __name__ == '__main__':
    sys.exit(main())
