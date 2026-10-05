#!/usr/bin/env python3
"""Evidence for L127 (affine annotation kill).

What this checks
----------------
1. The two-ones closed form s = 2^{q-1} U(g) against BOTH independent
   routes: the bit-lifting bijection (different algorithm) and direct
   orbit realization (the orbit of s realizes W(q, j)); the m = 3,
   b = 1 parity forms U(g) = (2^g - 1)/3 (g even), (5 2^g - 1)/3
   (g odd) to g = 39.
2. Thresholds on two-ones dip words: N from the threshold identity
   agrees with direct orbit simulation (T^j(N) < N, and the previous
   class element, when >= 1, does not descend); the b = -1
   trivialization (rho <= 0, N = s off s = 0); the t = 0 bound
   (m 2^{q-1} + m^2 <= 2^{j-1} forces N = s).
3. The six-word certificate of _proof.md sec. 3 for every modulus M in
   {2, 3, 4, 8} (quick) / {2, 3, 4, 5, 6, 8, 9, 12, 16, 24, 30}
   (full), rigs (3, +1), (3, -1), (5, +1) plus (5, -1), (7, +1),
   (9, +1) in full: all six witnesses are dip words in one signature
   cell (j, a, val all congruent mod M), on one constant-k stratum
   with k != 0 at b = -1, satisfying the two-exponential identity
   m s = (1 + 2k) 2^{j-1} - b 2^{q-1} and N = s; the six-point affine
   system is EXACTLY INFEASIBLE (Gaussian elimination over Q) for
   both s and N; and every 2x2 subgrid (drop one j-column) IS
   feasible -- the three-j geometric leg is load-bearing.
4. Population census: over ALL dip words at rig (3, +1) to level 12
   (quick, cells with population >= 8) / 16 (full, all 64 realized
   cells), every signature cell mod 4 is affinely infeasible for N.
5. Single-parameter honesty exhibits: the class-1 spine
   (N = 3 val + 2 at even length, 2 N = 3 val + 3 at odd length) and
   each fixed-q two-ones column ARE exactly affine -- the kill is a
   two-parameter phenomenon; and the t = 1 exhibits (class-1 spine
   N = 1 + 2^j at every j >= 4; the rebound class s = 7 at j = 8
   with a = 5, rho = 347, d = 13, N = 263).
6. Mutation falsifiability: a synthetic affine map passes the same
   six-point feasibility checker (the checker can accept); a
   corrupted class value is caught by the bijection cross-check; a
   corrupted threshold is caught by the orbit minimality check.

Exact integer and Fraction arithmetic only; deterministic.
Exit 0 iff all checks pass.

Runtime: ~0.2 s (--quick), ~2.2 s (default = full).
"""

import sys
from itertools import combinations
from math import gcd
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from tools import Checker, evidence_parser
from util.annotation import (affine_feasible, closed_form_class, k_of_gap,
                             multiplicative_order, orbit_word,
                             residue_of_prefix, step, threshold,
                             two_ones_word, word_stats)

RIGS = ((3, 1), (3, -1), (5, 1))
EXTRA_RIGS = ((5, -1), (7, 1), (9, 1))


def lcm(*values):
    result = 1
    for value in values:
        result = result * value // gcd(result, value)
    return result


def check_closed_form(checker, quick):
    q_max, extra = (8, 20) if quick else (12, 39)
    ok = True
    for m, b in RIGS:
        for q in range(1, q_max + 1):
            for j in range(q + 1, q_max + 2):
                word = two_ones_word(q, j)
                s = closed_form_class(q, j, m, b)
                ok &= s == residue_of_prefix(word, m, b)
                ok &= orbit_word(s if s else s + (1 << j), j, m, b) == word
    checker.check('closed form s = 2^{q-1} U(g) matches the bit-lifting '
                  'bijection AND direct orbit realization '
                  '(three rigs, q <= %d)' % q_max, ok)
    ok = True
    for g in range(1, extra + 1):
        modulus = 1 << (g + 1)
        u = (pow(3, -1, modulus) * ((1 << g) - 1)) % modulus
        expected = ((1 << g) - 1) // 3 if g % 2 == 0 else (5 * (1 << g) - 1) // 3
        ok &= u == expected
    checker.check('m = 3, b = 1 parity forms U(g) = (2^g - 1)/3 (even g), '
                  '(5 2^g - 1)/3 (odd g) to g = %d' % extra, ok)


def check_thresholds(checker, quick):
    j_max = 10 if quick else 14
    ok_identity = ok_minimal = True
    ok_negative = ok_bound = True
    for m, b in RIGS:
        for q in range(1, j_max):
            for j in range(q + 1, j_max + 1):
                if (1 << j) <= m ** 2:
                    continue                      # not a dip word
                word = two_ones_word(q, j)
                a, _, rho = word_stats(word, m, b)
                d = (1 << j) - m ** a
                s = closed_form_class(q, j, m, b)
                n = threshold(s, j, d, rho)
                value = n
                for _ in range(j):
                    value = step(value, m, b)
                ok_identity &= value < n
                previous = n - (1 << j)
                if previous >= 1:
                    value = previous
                    for _ in range(j):
                        value = step(value, m, b)
                    ok_minimal &= value >= previous
                if b == -1:
                    ok_negative &= rho <= 0 and n == s
                if b == 1 and m * (1 << (q - 1)) + m ** 2 <= (1 << (j - 1)):
                    ok_bound &= n == s
    checker.check('threshold identity: T^j(N) < N by direct orbit '
                  'simulation on all two-ones dip words (three rigs, '
                  'j <= %d)' % j_max, ok_identity)
    checker.check('minimality: the previous class element does not '
                  'descend', ok_minimal)
    checker.check('b = -1 trivialization: rho <= 0 and N = s', ok_negative)
    checker.check('t = 0 bound: m 2^{q-1} + m^2 <= 2^{j-1} forces N = s',
                  ok_bound)


def build_certificate(m, b, modulus):
    """The six-word certificate of _proof.md sec. 3 for (m, b) and M."""
    e2 = (modulus & -modulus).bit_length() - 1
    odd_part = modulus >> e2
    pi = multiplicative_order(2, odd_part)
    order = multiplicative_order(2, m)
    d_step = lcm(2 * order, pi, modulus)
    q0 = e2 + 2
    g = 3 * d_step + 4 * order
    while g % (2 * order):
        g += 1
    j0 = q0 + g
    grid = [(q, j) for q in (q0, q0 + d_step)
            for j in (j0, j0 + d_step, j0 + 2 * d_step)]
    points_s, points_n = [], []
    k_values, signatures = set(), set()
    conditions = True
    for q, j in grid:
        word = two_ones_word(q, j)
        a, val, rho = word_stats(word, m, b)
        d = (1 << j) - m ** a
        conditions &= d > 0
        s = closed_form_class(q, j, m, b)
        k = k_of_gap(j - q, m, b)
        k_values.add(k)
        signatures.add((j % modulus, a % modulus, val % modulus))
        conditions &= m * s == (1 + 2 * k) * (1 << (j - 1)) - b * (1 << (q - 1))
        n = threshold(s, j, d, rho)
        conditions &= n == s
        if b == -1:
            conditions &= k != 0
        points_s.append(((j, a, val), s))
        points_n.append(((j, a, val), n))
    conditions &= len(k_values) == 1 and len(signatures) == 1
    return grid, points_s, points_n, conditions


def check_certificates(checker, quick):
    moduli = (2, 3, 4, 8) if quick else (2, 3, 4, 5, 6, 8, 9, 12, 16, 24, 30)
    rigs = RIGS if quick else RIGS + EXTRA_RIGS
    built = infeasible = subgrids_ok = 0
    conditions_ok = True
    for m, b in rigs:
        for modulus in moduli:
            grid, points_s, points_n, conditions = \
                build_certificate(m, b, modulus)
            conditions_ok &= conditions
            built += 1
            if not affine_feasible(points_s) and not affine_feasible(points_n):
                infeasible += 1
            j_columns = sorted({j for _, j in grid})
            for pair in combinations(j_columns, 2):
                subgrid = [point for point in points_s
                           if point[0][0] in pair]
                if affine_feasible(subgrid):
                    subgrids_ok += 1
    checker.check('six-word certificates: %d built (%d rigs x %d moduli), '
                  'all side conditions hold (dip, co-cell, constant k, '
                  'two-exponential identity, N = s, k != 0 at b = -1)'
                  % (built, len(rigs), len(moduli)), conditions_ok)
    checker.check('all %d six-point systems exactly infeasible for both '
                  's and N (Gaussian elimination over Q)' % built,
                  infeasible == built)
    checker.check('honesty datum: every 2x2 subgrid (drop one j-column) '
                  'IS feasible -- %d/%d; three j-values are load-bearing'
                  % (subgrids_ok, 3 * built), subgrids_ok == 3 * built)


def check_census(checker, quick):
    level, minimum = (12, 8) if quick else (16, 0)
    cells = {}
    for j in range(1, level + 1):
        for val in range(1 << j):
            word = tuple((val >> i) & 1 for i in range(j))
            a, value, rho = word_stats(word, 3, 1)
            d = (1 << j) - 3 ** a
            if d <= 0:
                continue
            s = residue_of_prefix(word, 3, 1)
            n = threshold(s, j, d, rho)
            key = (j % 4, a % 4, value % 4)
            cells.setdefault(key, []).append(((j, a, value), n))
    tested = {key: points for key, points in cells.items()
              if len(points) >= minimum}
    ok = not any(affine_feasible(points) for points in tested.values())
    checker.check('census at rig (3, +1), dip words to level %d: all %d '
                  'realized signature cells mod 4 (population >= %d) '
                  'affinely infeasible for N' % (level, len(tested), minimum),
                  ok and (quick or len(tested) == 64))


def check_exhibits(checker):
    ok = True
    for j in range(4, 20):
        word = orbit_word(1, j, 3, 1)
        a, val, rho = word_stats(word, 3, 1)
        d = (1 << j) - 3 ** a
        s = residue_of_prefix(word, 3, 1)
        n = threshold(s, j, d, rho)
        ok &= s == 1 and n == 1 + (1 << j)
        ok &= (n == 3 * val + 2 if j % 2 == 0 else 2 * n == 3 * val + 3)
    checker.check('class-1 spine: s = 1, N = 1 + 2^j (j >= 4), and the '
                  'exact affine laws N = 3 val + 2 (even j), '
                  '2 N = 3 val + 3 (odd j) -- single-parameter '
                  'subfamilies can be affine', ok)
    ok = True
    for q in range(1, 6):
        points = []
        for j in range(q + 4, q + 12):
            word = two_ones_word(q, j)
            a, val, _ = word_stats(word, 3, 1)
            points.append(((j, a, val), closed_form_class(q, j, 3, 1)))
        even = [((0, 0, point[0][2]), point[1])
                for point in points if point[0][0] % 2 == 0]
        ok &= affine_feasible(even)
    checker.check('fixed-q two-ones columns (one gap parity) are affine '
                  'in val -- the kill is a two-parameter phenomenon', ok)
    word = orbit_word(7, 8, 3, 1)
    a, val, rho = word_stats(word, 3, 1)
    d = (1 << 8) - 3 ** a
    s = residue_of_prefix(word, 3, 1)
    n = threshold(s, 8, d, rho)
    checker.check('t = 1 rebound exhibit: s = 7 at j = 8 has a = 5, '
                  'rho = 347, d = 13, N = 263 > s',
                  (s, a, rho, d, n) == (7, 5, 347, 13, 263))


def check_mutations(checker):
    synthetic = []
    for q, j in [(3, 20), (3, 24), (3, 28), (5, 20), (5, 24), (5, 28)]:
        word = two_ones_word(q, j)
        a, val, _ = word_stats(word, 3, 1)
        synthetic.append(((j, a, val), 3 * j + 2 * a - val + 7))
    checker.check('control: a synthetic affine map PASSES the same '
                  'six-point feasibility checker (the checker can accept)',
                  affine_feasible(synthetic))
    s = closed_form_class(4, 9, 3, 1)
    checker.check('mutation: a corrupted class value (s + 2) is caught by '
                  'the bijection cross-check',
                  s + 2 != residue_of_prefix(two_ones_word(4, 9), 3, 1))
    corrupted = 263 - (1 << 8)
    value = corrupted
    for _ in range(8):
        value = step(value, 3, 1)
    checker.check('mutation: a corrupted threshold (N - 2^j) is caught by '
                  'the orbit check (no descent)', value >= corrupted)


def main():
    arguments = evidence_parser(
        'Verify L127: the certificate annotation map p -> (s_p, N_p) '
        'admits no fixed-modulus affine-family representation in '
        '(j, a_p, val(p)).').parse_args()
    checker = Checker()
    quick = arguments.quick
    check_closed_form(checker, quick)
    check_thresholds(checker, quick)
    check_certificates(checker, quick)
    check_census(checker, quick)
    check_exhibits(checker)
    check_mutations(checker)
    sys.exit(checker.finish())


if __name__ == '__main__':
    main()
