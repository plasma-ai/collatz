#!/usr/bin/env python3
"""Machine evidence for L48 (b-blindness theorem).

The claim: the L47 survival structure is blind to the additive
constant b; at class level the (m,-b) never-dipped set is the exact
mod-2^k negation of the (m,b) set; and the T_{3,-1} cycle
5 -> 7 -> 10 never dips, fencing survival-derived statements away
from deciding convergence. All legs exact integer arithmetic; no
floats, no randomness.

  leg A  conjugation identity: T_{m,-b}(-n) = -T_{m,b}(n) for every
         n in a two-sided integer sweep, all four (m, b) rigs, plus
         the parity-preservation fact parity(-n) = parity(n) on odd
         and even branches separately;
  leg B  class involution: the never-dipped class sets S_{m,b}(k)
         built from the ACTUAL maps for the four rigs; requires
         S_{m,-b}(k) == {(2^k - s) mod 2^k : s in S_{m,b}(k)} as
         sets and equal cardinalities, for both m;
  leg C  scope boundaries: for m = 3 every (3,+1)-survivor class is
         == 3 mod 4 and every (3,-1)-survivor class is == 1 mod 4
         (k >= 2 disjointness), the symmetric difference is 2|S|;
         at k = 1 both sets equal {1}; for m = 5 the two survivor
         sets INTERSECT (a common class is exhibited) -- the m = 3
         disjointness is not a family fact;
  leg D  the falsifier: the T_{3,-1} orbit of 5 is the cycle
         {5, 7, 10}; its parity word (110 repeating) satisfies
         3^{a_j} > 2^j at every level j <= KCYC -- a positive
         never-dipping orbit;
  leg E  threshold vacuity: rho_p <= 0 for b = -1, verified
         exhaustively over ALL parity words of length <= LRHO by the
         recursion rho_{i+1} = m^{v_i} rho_i + v_i b 2^i (m = 3 and
         m = 5), with the b = +1 control realizing rho_p > 0;
  leg F  mutation falsifiability: (F1) refusing to flip b (comparing
         the word of -n under T_{m,b} itself) must break the word
         correspondence; (F2) a shifted involution
         s -> (2^k - s + 1) mod 2^k must break the set identity.
         Both mutations are required to be DETECTED.

Usage:
    python3 main.py           # full mode:  KSET = 16, KCYC = 999, LRHO = 14
    python3 main.py --quick   # quick mode: KSET = 11, KCYC = 200, LRHO = 10

Exit 0 = all legs green. Measured runtime: --quick ~0.1 s, full
~0.4 s (Python 3.13).
"""

import sys

from tools import Checker, evidence_parser

RIGS = ((3, 1), (3, -1), (5, 1), (5, -1))


def t_step_z(n, m, b):
    """The shortcut step on ALL of Z (n/2 even, (mn+b)/2 odd)."""
    return n // 2 if n % 2 == 0 else (m * n + b) // 2


def survivor_set(m, b, k):
    """Never-dipped classes mod 2^k from the actual map T_{m,b}."""
    two_k = 1 << k
    out = set()
    for s in range(two_k):
        n = s + two_k  # positive representative
        mpow = 1
        alive = True
        for j in range(1, k + 1):
            if n % 2 == 1:
                mpow *= m
            n = t_step_z(n, m, b)
            if mpow <= (1 << j):
                alive = False
                break
        if alive:
            out.add(s)
    return out


def parity_word(n, m, b, k):
    """Length-k parity word of n under T_{m,b}, over Z."""
    word = []
    for _ in range(k):
        word.append(n % 2)  # Python % is nonnegative for modulus 2
        n = t_step_z(n, m, b)
    return tuple(word)


arguments = evidence_parser(
    'Verify L48: construction-level b-blindness realized on class '
    'sets, the negation involution, the m = 3 disjointness with its '
    'scope boundaries, the never-dipping T_{3,-1} cycle, and the '
    'b = -1 threshold vacuity.').parse_args()
KSET = 11 if arguments.quick else 16
KCYC = 200 if arguments.quick else 999
LRHO = 10 if arguments.quick else 14
checker = Checker()

# leg A: conjugation identity on a two-sided sweep
SWEEP = range(-2000, 2001)
for m, b in RIGS:
    checker.check(f'A: T_({m},{-b:+d})(-n) = -T_({m},{b:+d})(n) '
                  f'for |n| <= 2000',
                  all(t_step_z(-n, m, -b) == -t_step_z(n, m, b)
                      for n in SWEEP))
checker.check('A: negation preserves parity on the sweep',
              all((-n) % 2 == n % 2 for n in SWEEP))

# leg B: class involution as exact set identity, both m
sets = {(m, b): survivor_set(m, b, KSET) for m, b in RIGS}
two_k = 1 << KSET
for m in (3, 5):
    p, q = sets[(m, 1)], sets[(m, -1)]
    checker.check(f'B: m={m}: S_({m},-1)({KSET}) is the exact mod-2^'
                  f'{KSET} negation of S_({m},+1)({KSET})',
                  q == {(two_k - s) % two_k for s in p})
    checker.check(f'B: m={m}: counts equal (|S| = {len(p)})',
                  len(p) == len(q))

# leg C: scope boundaries
p3, q3 = sets[(3, 1)], sets[(3, -1)]
checker.check('C: every (3,+1)-survivor is == 3 mod 4, every '
              '(3,-1)-survivor is == 1 mod 4; sets disjoint',
              all(s % 4 == 3 for s in p3) and all(s % 4 == 1 for s in q3)
              and not (p3 & q3)
              and len(p3 ^ q3) == 2 * len(p3))
checker.check('C: k = 1 boundary: both m = 3 survivor sets equal {1}',
              survivor_set(3, 1, 1) == {1} == survivor_set(3, -1, 1))
p5, q5 = sets[(5, 1)], sets[(5, -1)]
checker.check('C: m = 5 control: the two survivor sets intersect '
              '(no disjointness claimed)', len(p5 & q5) > 0)

# leg D: the falsifier cycle and its never-dip inequality
orbit = [5]
for _ in range(3):
    orbit.append(t_step_z(orbit[-1], 3, -1))
checker.check('D: T_(3,-1) orbit of 5 is the cycle 5 -> 7 -> 10 -> 5',
              orbit == [5, 7, 10, 5])
a, mpow, ok = 0, 1, True
n = 5
for j in range(1, KCYC + 1):
    if n % 2 == 1:
        mpow *= 3
    n = t_step_z(n, 3, -1)
    if mpow <= (1 << j):
        ok = False
        break
checker.check(f'D: the cycle word never dips: 3^(a_j) > 2^j for '
              f'every j <= {KCYC}', ok)

# leg E: rho_p <= 0 for b = -1, exhaustive over words; b = +1 control
for m in (3, 5):
    all_neg = True
    some_pos = False
    for L in range(1, LRHO + 1):
        for bits in range(1 << L):
            rho_minus, rho_plus = 0, 0
            for i in range(L):
                v = (bits >> i) & 1
                rho_minus = (m ** v) * rho_minus + v * (-1) * (1 << i)
                rho_plus = (m ** v) * rho_plus + v * (+1) * (1 << i)
            if rho_minus > 0:
                all_neg = False
            if rho_plus > 0:
                some_pos = True
    checker.check(f'E: m={m}: rho <= 0 for b = -1 on ALL words of '
                  f'length <= {LRHO}; b = +1 control realizes rho > 0',
                  all_neg and some_pos)

# leg F1: refusing to flip b breaks the word correspondence
mismatch = any(parity_word(-n, 3, 1, 12) != parity_word(n, 3, 1, 12)
               for n in range(1, 500, 2))
match_all = all(parity_word(-n, 3, -1, 12) == parity_word(n, 3, 1, 12)
                for n in range(1, 500, 2))
checker.check('F1: word correspondence holds with the flip and is '
              'DETECTED broken without it', match_all and mismatch)

# leg F2: shifted involution breaks the set identity
checker.check('F2: shifted involution s -> (2^k - s + 1) is detected',
              q3 != {(two_k - s + 1) % two_k for s in p3})

sys.exit(checker.finish())
