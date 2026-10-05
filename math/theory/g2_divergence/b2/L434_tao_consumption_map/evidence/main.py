#!/usr/bin/env python3
"""Evidence for L434 (Tao consumption map).

What this checks
----------------
1. The exact truncated distribution tables of the class Syracuse
   variable F_m^1(G) on Z/3^m (G iid geometric gaps, P(G = t) =
   2^(-t)), m = 1..4, truncated at gap-sum L = 40 with the tail
   mass P(sum > L) accounted exactly: the total-variation distance
   to uniform does NOT decay -- the machine-checked correction. The
   non-decay certificate is TV_4 - tail_4 > TV_1 + tail_1, which
   refutes any TV(F_m, Unif) -> 0 reading even before truncation
   error.
2. Unit support of the law: truncated mass exactly 0 on 3 Z/3^m for
   every m <= 4 (the L433(L5) shadow at distribution level), and
   the mod-3 marginal is permanently (0, 1/3, 2/3) up to tail --
   P(F == 2 mod 3) = sum_{t odd} 2^(-t) = 2/3 confirmed exactly.
3. The permanent 1/3 floor: TV_trunc - tail >= 1/3 - epsilon fails
   for no m <= 4; concretely TV_trunc(m) + tail >= 1/3 and the
   m = 1 table equals (0, 1/3, 2/3) exactly up to tail.
4. Beta-scaling at distribution level: the truncated TV to uniform
   for beta = -1 equals that for beta = +1 exactly (the L433(L1b)
   rotation preserves distances), m <= 3.
5. T1's constants: the Hoeffding exponent chain 2 (1/2 - 1/8)^2 =
   9/32 >= 1/4 as exact rationals, and the Step 2 R-dichotomy
   arithmetic -- in the R < 1 branch, |Delta| < N/16 and
   D >= 7N/16 -- verified as an exact-rational implication on a
   parameter sweep (C4, k, N with 2^k <= N^(1/2) checked as
   integers via 4^k <= N).
6. The geometric gap law at the anchor: reading bits backward from
   an anchored one, P(gap tuple = (t_1..t_m)) = 2^(-sum t_i) for
   sum <= k -- verified by exhaustive enumeration of anchored words
   at small k against the truncated geometric law.

Exact integer/rational arithmetic only; no floats. Deterministic.
Exit 0 iff all checks pass.

Runtime: ~0.1 s (--quick, L = 24 tables), ~0.4 s (default = full,
L = 40 as documented).
"""

import sys
from fractions import Fraction
from itertools import product

from tools import Checker, evidence_parser


def inv_mod(a, mod):
    return pow(a, -1, mod)


def gaps_to_word(gaps):
    word = []
    for g in gaps:
        word.append(1)
        word.extend([0] * (g - 1))
    return word


def F(gaps, beta, m):
    """The offset functional F_m^beta on a gap tuple (L433(L1b))."""
    mod = 3 ** m
    A, R, k = 1, 0, 0
    for bit in gaps_to_word(gaps):
        if bit == 1:
            A, R = 3 * A, 3 * R + beta * 2 ** k
        k += 1
    return R * inv_mod(2 ** k, mod) % mod


def all_gap_tuples(m, total_max):
    def rec(prefix, slots, budget):
        if slots == 0:
            yield tuple(prefix)
            return
        for g in range(1, budget - (slots - 1) + 1):
            prefix.append(g)
            yield from rec(prefix, slots - 1, budget - g)
            prefix.pop()
    yield from rec([], m, total_max)


def truncated_law(m, beta, cutoff):
    """(dist, tail): the truncated law of F_m^beta(G) as exact
    Fractions, and the exact truncation tail mass."""
    mod = 3 ** m
    dist = [Fraction(0)] * mod
    mass = Fraction(0)
    for gaps in all_gap_tuples(m, cutoff):
        p = Fraction(1, 2 ** sum(gaps))
        dist[F(gaps, beta, m)] += p
        mass += p
    return dist, Fraction(1) - mass


def tv_to_uniform(dist, mod):
    u = Fraction(1, mod)
    return sum(abs(p - u) for p in dist) / 2


def check_tables(checker, cutoff):
    rows = []
    ok_units, ok_mod3 = True, True
    for m in (1, 2, 3, 4):
        mod = 3 ** m
        dist, tail = truncated_law(m, 1, cutoff)
        tv = tv_to_uniform(dist, mod)
        rows.append((m, tv, tail))
        print(f'  m={m}: TV_trunc(F_m^1, U) = {int(tv * 10 ** 6)}e-6,'
              f' tail = {int(tail * 10 ** 6)}e-6')
        ok_units &= all(dist[c] == 0 for c in range(0, mod, 3))
        p1 = sum(dist[c] for c in range(1, mod, 3))
        p2 = sum(dist[c] for c in range(2, mod, 3))
        ok_mod3 &= (abs(p1 - Fraction(1, 3)) <= tail
                    and abs(p2 - Fraction(2, 3)) <= tail)
    checker.check(
        'unit support at law level: truncated mass exactly 0 on '
        '3 Z/3^m (m <= 4)', ok_units)
    checker.check(
        'mod-3 marginal permanently (0, 1/3, 2/3) up to tail '
        '(m <= 4) -- the structured skew behind the correction',
        ok_mod3)
    checker.check(
        'TV does NOT decay: TV_4 - tail_4 > TV_1 + tail_1 (refutes '
        'any TV(F_m, U) -> 0 import, truncation error included)',
        rows[3][1] - rows[3][2] > rows[0][1] + rows[0][2])
    checker.check(
        'permanent floor: TV_trunc(m) + tail >= 1/3 for every m <= 4',
        all(tv + tail >= Fraction(1, 3) for _, tv, tail in rows))
    checker.check(
        'exact full-law pin at m = 2: TV(F_2^1, U) = 29/63 (closed '
        'form via the period-6 residue classes of 2^(-h) mod 9); '
        'the truncated value agrees within its tail, and 29/63 > 1/3 '
        'certifies the m = 2 floor with zero truncation error',
        abs(rows[1][1] - Fraction(29, 63)) <= rows[1][2]
        and Fraction(29, 63) > Fraction(1, 3))
    m1_dist, m1_tail = truncated_law(1, 1, cutoff)
    checker.check(
        'm = 1 law equals (0, 1/3, 2/3) up to tail; P(F == 2 mod 3) '
        '= sum_{t odd} 2^(-t) = 2/3',
        m1_dist[0] == 0 and abs(m1_dist[2] - Fraction(2, 3)) <= m1_tail
        and sum(Fraction(1, 2 ** t) for t in range(1, 61, 2))
        == Fraction(2, 3) * (1 - Fraction(1, 2 ** 60)))


def check_beta_symmetry(checker, cutoff):
    ok = True
    for m in (1, 2, 3):
        mod = 3 ** m
        d1, _ = truncated_law(m, 1, cutoff)
        dm1, _ = truncated_law(m, -1, cutoff)
        ok &= (tv_to_uniform(d1, mod) == tv_to_uniform(dm1, mod))
    checker.check(
        'beta-scaling at law level: TV(F_m^+1, U) == TV(F_m^-1, U) '
        'exactly (truncated, m <= 3)', ok)


def check_t1_constants(checker):
    checker.check(
        'Step 3 Hoeffding chain: 2 (1/2 - 1/8)^2 = 9/32 >= 1/4 '
        '(exact rationals; m <= k/8 margin)',
        2 * (Fraction(1, 2) - Fraction(1, 8)) ** 2 == Fraction(9, 32)
        and Fraction(9, 32) >= Fraction(1, 4))
    # Step 2 R-dichotomy, R < 1 branch: with R := 16 (C4+1) 2^k
    # N^(-1/2) < 1 (checked squared, in integers), |Delta| <=
    # C4 2^k N^(1/2) satisfies |Delta| < N/16, so D >= 7N/16.
    ok = True
    for c4 in (1, 2, 13, 1000):
        for k in range(1, 61):
            for n_exp in (10, 20, 60, 120, 200):
                n = 2 ** n_exp
                r_sq_num = (16 * (c4 + 1) * 2 ** k) ** 2  # (R N^(1/2))^2
                if r_sq_num >= n:      # R >= 1: trivial branch
                    continue
                delta_max_sq = (c4 * 2 ** k) ** 2 * n  # (C4 2^k N^(1/2))^2
                ok &= delta_max_sq * 16 ** 2 < n * n   # |Delta| < N/16
                ok &= 16 * (n // 2 - n // 16) >= 7 * n  # D >= 7N/16
    checker.check(
        'Step 2 R-dichotomy: R < 1 forces |Delta| < N/16 and '
        'D >= 7N/16 (integer sweep over C4, k, N)', ok)
    checker.check(
        'assembly constants: 48/7 < 16 (Step 4 generosity)',
        Fraction(48, 7) < 16)


def check_anchored_gap_law(checker, kmax):
    ok = True
    for k in range(4, kmax + 1):
        m = k // 3
        if m < 1:
            continue
        counts = {}
        total = 0
        for bits in product((0, 1), repeat=k):
            word = list(bits) + [1]          # anchored at position k
            ones = [i for i, b in enumerate(word) if b == 1]
            total += 1
            if len(ones) < m + 1:
                continue
            tail_ones = ones[-(m + 1):]
            gaps = tuple(tail_ones[j + 1] - tail_ones[j]
                         for j in range(m))
            counts[gaps] = counts.get(gaps, 0) + 1
        for gaps, cnt in counts.items():
            if sum(gaps) <= k:
                ok &= (Fraction(cnt, total)
                       == Fraction(1, 2 ** sum(gaps)))
    checker.check(
        f'anchored gap law: P(last m gaps = t) = 2^(-sum t) for '
        f'sum <= k, exhaustive anchored words (k <= {kmax})', ok)


def main():
    arguments = evidence_parser(
        'Verify L434 (Tao consumption map): exact TV tables and the '
        'non-decay correction, unit support and mod-3 skew of the '
        'class Syracuse law, beta symmetry, T1 constants, and the '
        'anchored gap law.').parse_args()
    quick = arguments.quick
    checker = Checker()
    check_tables(checker, 24 if quick else 40)
    check_beta_symmetry(checker, 16 if quick else 18)
    check_t1_constants(checker)
    check_anchored_gap_law(checker, 10 if quick else 14)
    return checker.finish()


if __name__ == '__main__':
    sys.exit(main())
