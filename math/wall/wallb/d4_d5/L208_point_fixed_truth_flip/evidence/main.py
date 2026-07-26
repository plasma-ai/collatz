#!/usr/bin/env python3
"""Evidence for L208 (the point-fixed truth-flip at p_3 = -1/3).

Self-contained battery; the Lemma S legs and the mirror-control leg
are vendored re-derivations (no code shared with any other row's
evidence). Structure mirrors the committed order: mirror control
FIRST, then the shell batteries, the covariant controls with the
x = 1 fence, and the bookkeeping demonstrator.

What this checks
----------------
1. The coordinate identity e_{q,c}(x) = nu_2(qx + c) = v_2(x + c/q)
   on odd grids, q in {3, 5, 9}, both signs (exact Fractions).
2. Lemma S: on odd |x| <= 10^4, x == 3 mod 4 <=> nu_2(3x + 1) = 1;
   the big members 3*2^181 - 1 and 5*2^200 - 1 lie in the shell;
   the converse direction including even x (nu_2(3x + 1) = 0); the
   climb anchors 2^t(2w + 1) - 1 (t >= 2) lie in the coset.
3. Mirror-control leg: nu_2(3x + 1) = 1 on F_- = {2^t(2w+1) - 1};
   the naive swap nu_2(3x - 1) on F_- is 2 uniformly for t >= 3 and
   w-VARYING at t = 2 (values {3, 4, 5}); the mu-mirrored
   F_+ = {2^t(2w+1) + 1} restores nu_2(3x - 1) = 1; the full
   mu-table (map sign x family tail) is letter/order-preserved
   under simultaneous mu.
4. B1 (letter flip): on S_q, e_{q,+1} = 1 and e_{q,-1} >= 2, for
   q in {3, 5, 9}, grids plus a big shell member near 2^181.
5. B2 (order flip): T_{3,+1} > x on S_3; T_{3,-1} < x on S_3
   UNIVERSALLY; descent witnesses T_{5,-1}(5) = 3, T_{9,-1}(9) = 5
   and in-shell ASCENT witnesses T_{5,-1}(17) = 21,
   T_{9,-1}(5) = 11 (universal reversal fails at q = 5, 9 -- exact
   values, shell membership verified).
6. B2' (forced-orbit consequence): first S_3-exit value > x at
   c = +1 and < x at c = -1; in-shell run length equals
   nu_2(x+1) - 1 with the closed form x_i = 3^i 2^{s-i} u - 1
   verified stepwise; the edge s = 2 (single in-shell step); the
   big members 2^181 - 1 and 3*2^181 - 1 exit above entry with the
   exact run count.
7. B3 (dual ball): on x == 1 mod 4, x > 1: e_{3,-1} = 1 with
   ascent and e_{3,+1} >= 2 with descent -- the partition swaps the
   same way.
8. B4 (covariant controls, FENCED): e_{q,-1} = 1 on the 1/2-shell
   of +1/q at q in {3, 5, 9}; T_{3,-1} ascends there for every
   member x > 1. The fence's counterexample is asserted
   positively: x = 1 IS on the +1/3 shell and T_{3,-1}(1) = 1 (the
   trivial fixed point, no ascent), and it is the ONLY exception
   on the scanned shell.
9. B5 (bookkeeping demonstrator): the family-incidence statement
   flips under mu of the family alone.
10. Absorption: each climb anchor's in-shell run under T_{3,+1} is
    exactly t - 1 steps of response 3/2; the same anchors under
    T_{3,-1} respond <= 3/4 at the first step (2 < 3 < 4, exact).

Exact integer/Fraction arithmetic only; no floats. Deterministic.
Exit 0 iff all checks pass.

Runtime: ~0.2 s (--quick, grids to 10^4), ~1.5 s (default = full,
order grids to 2*10^5, fence grid to 10^5).
"""

import sys
from fractions import Fraction

from tools import Checker, evidence_parser
from tools.core.dyadic import v2, v2_fraction

BIG_A = 3 * 2 ** 181 - 1   # shell member (s = nu_2(x+1) = 181, u = 3)
BIG_B = 5 * 2 ** 200 - 1   # shell member (s = 200, u = 5)
BIG_P = 2 ** 181 - 1       # shell member (s = 181, u = 1)


def e_letter(q, c, x):
    return v2(q * x + c)


def t_step(q, c, x):
    value = q * x + c
    return value >> v2(value)


def first_exit(q, c, x):
    """(in-shell steps, exit value) for the T_{q,c}-orbit from a
    shell member x of S_q; caller guarantees termination."""
    steps = 0
    while v2(q * x + 1) == 1:      # membership in S_q (map-free test)
        x = t_step(q, c, x)
        steps += 1
    return steps, x


def main():
    arguments = evidence_parser(
        'L208: point-fixed truth-flip at p_3 = -1/3 -- ascent/descent '
        'flip on the fixed shell, forced first-exit comparison, '
        'covariant controls with the x = 1 fence.').parse_args()
    checker = Checker()
    grid_cap = 10 ** 4 if arguments.quick else 2 * 10 ** 5
    fence_cap = 10 ** 4 if arguments.quick else 10 ** 5

    # -- 1. coordinate identity (vendored one-line re-derivation) ------
    identity_ok = True
    for q in (3, 5, 9):
        for c in (1, -1):
            for x in range(1, 402, 2):
                identity_ok = identity_ok and \
                    e_letter(q, c, x) == v2_fraction(Fraction(x) + Fraction(c, q))
    checker.check('coordinate identity nu_2(qx + c) = v_2(x + c/q), odd '
                  'x <= 401, q in {3, 5, 9}, both signs', identity_ok)

    # -- 2. Lemma S (shell = 3 + 4 Z_2; vendored re-derivation) --------
    lemma_grid = all((x % 4 == 3) == (v2(3 * x + 1) == 1)
                     for x in range(-9999, 10 ** 4, 2))
    checker.check('Lemma S grid |x| <= 10^4 odd: x == 3 mod 4 <=> '
                  'nu_2(3x+1) = 1', lemma_grid)
    checker.check('Lemma S big members 3*2^181 - 1 and 5*2^200 - 1 in the '
                  'shell coset',
                  all(x % 4 == 3 and v2(3 * x + 1) == 1
                      for x in (BIG_A, BIG_B)))
    checker.check('Lemma S converse incl. even x: nu_2(3x+1) = 0 for even '
                  '|x| <= 10^4', all(v2(3 * x + 1) == 0
                                     for x in range(-9998, 10 ** 4, 2)))
    anchors = [2 ** t * (2 * w + 1) - 1
               for t in range(2, 13) for w in range(21)] \
        + [2 ** 181 * 3 - 1]
    checker.check('climb anchors 2^t(2w+1) - 1 (t = 2..12, w <= 20; '
                  't = 181) all in the shell coset',
                  all(x % 4 == 3 for x in anchors))

    # -- 3. mirror-control leg (run FIRST in the committed order) ------
    family_minus = [(t, w, 2 ** t * (2 * w + 1) - 1)
                    for t in range(2, 13) for w in range(21)]
    family_plus = [(t, w, 2 ** t * (2 * w + 1) + 1)
                   for t in range(2, 13) for w in range(21)]
    checker.check('m1: nu_2(3x+1) = 1 on F_- (t >= 2)',
                  all(v2(3 * x + 1) == 1 for (_, _, x) in family_minus))
    checker.check('m2: naive swap nu_2(3x-1) = 2 on F_- for t >= 3',
                  all(v2(3 * x - 1) == 2
                      for (t, _, x) in family_minus if t >= 3))
    t2_values = {v2(3 * x - 1) for (t, _, x) in family_minus if t == 2}
    checker.check('m2: nu_2(3x-1) w-VARYING at t = 2 (values incl. '
                  '{3, 4, 5}: nu_2 = 3 + nu_2(3w+1) moves with w)',
                  len(t2_values) >= 2 and {3, 4, 5} <= t2_values)
    checker.check('m3: nu_2(3x-1) = 1 on mu-mirrored F_+ (t >= 2)',
                  all(v2(3 * x - 1) == 1 for (_, _, x) in family_plus))
    # mu-table: letters/order per (map sign, family tail); simultaneous
    # mu preserves both entries.
    cell = {}
    for sign, family in ((1, family_minus), (-1, family_minus),
                         (1, family_plus), (-1, family_plus)):
        tail = '-' if family is family_minus else '+'
        letters = {e_letter(3, sign, x) for (_, _, x) in family}
        ascends = all(t_step(3, sign, x) > x for (_, _, x) in family)
        descends = all(t_step(3, sign, x) < x for (_, _, x) in family)
        cell[(sign, tail)] = (letters == {1}, ascends, descends)
    mu_table_ok = (cell[(1, '-')] == (True, True, False)
                   and cell[(-1, '-')] == (False, False, True)
                   and cell[(1, '+')] == (False, False, True)
                   and cell[(-1, '+')] == (True, True, False))
    checker.check('mu-table: (+1,F-) letter-1/ascent, (-1,F-) descent, '
                  '(+1,F+) descent, (-1,F+) letter-1/ascent', mu_table_ok)
    checker.check('simultaneous mu preserves letter/order data '
                  '(sign-blind transport)',
                  cell[(1, '-')] == cell[(-1, '+')]
                  and cell[(-1, '-')] == cell[(1, '+')])

    # -- 4. B1: letter flip on the fixed shell S_q ----------------------
    for q in (3, 5, 9):
        shell = [x for x in range(1, 2002, 2) if v2(q * x + 1) == 1]
        big = next(x for x in (BIG_A + 2 * k for k in range(100))
                   if v2(q * x + 1) == 1)
        members = shell + [big]
        checker.check(f'B1 q={q}: e_(q,+1) = 1 on S_q (grid + big member)',
                      all(e_letter(q, 1, x) == 1 for x in members))
        checker.check(f'B1 q={q}: e_(q,-1) >= 2 on S_q (grid + big member)',
                      all(e_letter(q, -1, x) >= 2 for x in members))

    # -- 5. B2: order flip on the fixed shell ---------------------------
    shell3 = [x for x in range(3, grid_cap, 4)] + [BIG_P, BIG_A]
    checker.check('B2 q=3 c=+1: T(x) > x on S_3 (grid + big members)',
                  all(t_step(3, 1, x) > x for x in shell3))
    checker.check('B2 q=3 c=-1: T(x) < x on S_3 UNIVERSALLY (same grid)',
                  all(t_step(3, -1, x) < x for x in shell3))
    checker.check('B2 descent witnesses: 5 in S_5, T_(5,-1)(5) = 3; '
                  '9 in S_9, T_(9,-1)(9) = 5',
                  v2(5 * 5 + 1) == 1 and t_step(5, -1, 5) == 3
                  and v2(9 * 9 + 1) == 1 and t_step(9, -1, 9) == 5)
    checker.check('B2 no universal reversal at q = 5, 9: 17 in S_5, '
                  'T_(5,-1)(17) = 21 > 17; 5 in S_9, T_(9,-1)(5) = 11 > 5',
                  v2(5 * 17 + 1) == 1 and t_step(5, -1, 17) == 21
                  and v2(9 * 5 + 1) == 1 and t_step(9, -1, 5) == 11)
    checker.check('universal-reversal scoping: 4 T_(q,-1)(x) <= qx - 1 '
                  '(e >= 2 bound) on every scanned shell, and qx - 1 < 4x '
                  'for all shell x iff q = 3 in the window',
                  all(4 * t_step(3, -1, x) <= 3 * x - 1 and 3 * x - 1 < 4 * x
                      for x in shell3)
                  and any(5 * x - 1 >= 4 * x
                          for x in range(1, 100, 2) if v2(5 * x + 1) == 1)
                  and any(9 * x - 1 >= 4 * x
                          for x in range(1, 100, 2) if v2(9 * x + 1) == 1))

    # -- 6. B2': forced first-exit comparison ---------------------------
    exit_grid = [x for x in range(3, min(grid_cap, 20002), 4)] \
        + [BIG_P, BIG_A]
    plus_ok, count_ok, closed_ok = True, True, True
    for x in exit_grid:
        s = v2(x + 1)
        u = (x + 1) >> s
        steps, exit_value = first_exit(3, 1, x)
        plus_ok = plus_ok and exit_value > x
        count_ok = count_ok and steps == s - 1
        # closed form verified at each in-shell index
        y = x
        form_ok = True
        for i in range(1, steps + 1):
            y = t_step(3, 1, y)
            form_ok = form_ok and y == 3 ** i * 2 ** (s - i) * u - 1
        closed_ok = closed_ok and form_ok
    checker.check("B2' q=3 c=+1: first S_3-exit value > x (grid + big "
                  'members)', plus_ok)
    checker.check("B2' q=3 c=+1: in-shell run length = nu_2(x+1) - 1",
                  count_ok)
    checker.check("B2' closed form x_i = 3^i 2^(s-i) u - 1 stepwise",
                  closed_ok)
    checker.check("B2' edge s = 2: x = 3 exits in one step to "
                  'T(3) = 5 > 3, 5 == 1 mod 4',
                  first_exit(3, 1, 3) == (1, 5) and 5 % 4 == 1)
    minus_ok = all(first_exit(3, -1, x)[1] < x
                   for x in exit_grid if x <= 20001)
    checker.check("B2' q=3 c=-1: first S_3-exit value < x (grid)", minus_ok)

    # -- 7. B3: the dual 1/4-ball ---------------------------------------
    ball = [x for x in range(5, fence_cap, 4)]   # x == 1 mod 4, x > 1
    checker.check('B3: e_(3,-1) = 1 on the ball x == 1 mod 4',
                  all(e_letter(3, -1, x) == 1 for x in ball))
    checker.check('B3 c=+1: T(x) < x on the ball (x > 1)',
                  all(t_step(3, 1, x) < x for x in ball))
    checker.check('B3 c=-1: T(x) > x on the ball (x > 1)',
                  all(t_step(3, -1, x) > x for x in ball))

    # -- 8. B4: covariant controls, FENCED ------------------------------
    for q in (3, 5, 9):
        plus_shell = [x for x in range(1, 2002, 2) if v2(q * x - 1) == 1]
        checker.check(f'B4 q={q}: e_(q,-1) = 1 on the 1/2-shell of +1/q '
                      '(transported point)',
                      all(e_letter(q, -1, x) == 1 for x in plus_shell))
    fence_shell = [x for x in range(1, fence_cap, 2) if v2(3 * x - 1) == 1]
    checker.check('B4 q=3 (FENCED): T_(3,-1)(x) > x for every shell '
                  'member x > 1 of the +1/3 shell',
                  all(t_step(3, -1, x) > x for x in fence_shell if x > 1))
    checker.check('fence exhibit: x = 1 IS on the +1/3 shell '
                  '(v_2(3 - 1) = 1) and T_(3,-1)(1) = 1 -- the trivial '
                  'fixed point does not ascend',
                  v2(3 * 1 - 1) == 1 and t_step(3, -1, 1) == 1)
    checker.check('fence uniqueness: x = 1 is the ONLY non-ascending '
                  'member on the scanned shell',
                  [x for x in fence_shell if not t_step(3, -1, x) > x]
                  == [1])
    checker.check('core-class adjacency: S_3 excludes x = 1 '
                  '(1 == 1 mod 4)', 1 % 4 != 3)

    # -- 9. B5: bookkeeping demonstrator --------------------------------
    incidence_minus = all(v2_fraction(Fraction(x) + Fraction(1, 3)) == 1
                          for (_, _, x) in family_minus)
    incidence_plus = all(v2_fraction(Fraction(x) + Fraction(1, 3)) == 1
                         for (_, _, x) in family_plus)
    checker.check('B5: "family at distance 1/2 from p_3" TRUE on F_-, '
                  'FALSE on mu(F_-) = F_+ -- flips under mu of the '
                  'family alone (BOOKKEEPING)',
                  incidence_minus and not incidence_plus)

    # -- 10. absorption: anchors run t - 1 in-shell steps at gain 3/2 ---
    absorption_ok = True
    for (t, _, x) in family_minus:
        steps, _ = first_exit(3, 1, x)
        absorption_ok = absorption_ok and steps == t - 1 \
            and 2 * t_step(3, 1, x) == 3 * x + 1 \
            and 4 * t_step(3, -1, x) <= 3 * x - 1
    checker.check('absorption: climb anchors run exactly t - 1 in-shell '
                  'steps at response 3/2; sign-swap response <= 3/4 at '
                  'the anchor (2 < 3 < 4 exact)', absorption_ok)

    return checker.finish()


if __name__ == '__main__':
    sys.exit(main())
