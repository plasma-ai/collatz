#!/usr/bin/env python3
"""Evidence for L156 (W-SAT engine witness, FENCED form).

What this checks
----------------
Instance (C1, S0) = (3, 10), canonical fenced roots u0 = 8 at
eps = +1 and u0 = 4 at eps = -1; surgered backward trees built to
depth 14 (full) / 10 (--quick). Per gauge, edge by edge on the box:

1. Labels are the genuine eps-system's: the forward map
   (odd u -> (3u + eps)/2, even halving) returns every tree child
   to its parent (BX1/BX3 instance).
2. Lemma-S branch SATURATED: s(O) == (2/3)(s + C1) at every O-edge.
3. 2-Lipschitz: s(child) <= 2 s(parent) with equality at E-edges;
   Size-Floor Lemma instance: every size >= 2 C1 = 6.
4. (D1)/(D2) windows in s~ = s + 2C1: s~(E) == 2 s~ - 2 C1 (slack
   exactly 2 C1) and s~(O) == (2/3) s~ + (4/3) C1 (saturated).
5. Violation: s(O) - (2/3) s(parent) == (2/3) C1 at every O-edge;
   additive gap vs the genuine law == (2/3) C1 + eps/3.
6. Ratio-Floor Lemma instance: s/label >= min(S0/u0, 2 C1) on the
   box; per-edge monotonicity at eps = +1; labels DISTINCT on the
   box (injectivity, the fenced reading).
7. THE FENCE: exact forward-orbit cycle detection shows u0 = 8
   (eps = +1) and u0 = 4 (eps = -1) are non-periodic.
8. Refutation of the UNFENCED form (walling of the door): each of
   the five eps = -1 roots {10, 34, 68, 82, 136} is PERIODIC; the
   backward cycle-lap slope is exactly 8/9 for the 3-cycle root 10
   and 2048/2187 for the 11-cycle roots (both < 1: sizes contract
   per lap, properness fails); u0 = 2 at eps = +1 is periodic; and
   the backward tree from root 10 revisits label 10 (injectivity
   fails concretely).
9. The O-chain drift recursion d -> (2/3) d + g contracts
   |d - 3g| by exactly 2/3 per step (60 exact iterations, three
   starts).
10. Breakage-zone placement integers for the exponent-mode door:
    2^63 > 3^32; 31/16 < 63/32 < 2; 2 - 63/32 = 1/32 < 1/16.

Exact integer/Fraction arithmetic only; no floats. Deterministic.
Exit 0 iff all checks pass.

Runtime: < 0.5 s in both modes (--quick depth 10, full depth 14;
O-children are rare, so the boxes stay small).
"""

import sys
from fractions import Fraction

from tools import Checker, evidence_parser

C1 = Fraction(3)
S0 = Fraction(10)
ROOTS = {+1: 8, -1: 4}                 # canonical fenced roots
PERIODIC_MINUS = [10, 34, 68, 82, 136]  # unfenced-form refuters


def forward(u, eps):
    """The genuine eps-system forward map, shortcut form."""
    return (3 * u + eps) // 2 if u % 2 else u // 2


def eventual_cycle(u, eps):
    """The eventual forward cycle of u (exact detection)."""
    seen = {}
    x = u
    while x not in seen:
        seen[x] = len(seen)
        x = forward(x, eps)
    cycle = [x]
    y = forward(x, eps)
    while y != x:
        cycle.append(y)
        y = forward(y, eps)
    return cycle


def build_tree(root, eps, depth):
    """Surgered backward tree: (label, size, kind, parent_label,
    parent_size); kind in {root, E, O}."""
    nodes = [(root, S0, 'root', None, None)]
    frontier = [(root, S0)]
    for _ in range(depth):
        nxt = []
        for w, s in frontier:
            nxt.append((2 * w, 2 * s))
            nodes.append((2 * w, 2 * s, 'E', w, s))
            num = 2 * w - eps
            if num % 3 == 0:
                u = num // 3
                if u >= 1 and u % 2 == 1 and u != w:
                    so = Fraction(2, 3) * (s + C1)
                    nxt.append((u, so))
                    nodes.append((u, so, 'O', w, s))
        frontier = nxt
    return nodes


def lap_slope(root, eps):
    """Backward cycle-lap size multiplier of a periodic root:
    2 per even cycle member (backward E-edge), 2/3 per odd one
    (backward O-edge)."""
    slope = Fraction(1)
    for a in eventual_cycle(root, eps):
        slope *= 2 if a % 2 == 0 else Fraction(2, 3)
    return slope


def main():
    arguments = evidence_parser(
        'Verify L156: W-SAT compliance/violation on the box at the '
        'canonical fenced roots, the fence itself, the periodic-root '
        'refutation of the unfenced form, and the placement '
        'integers.').parse_args()
    checker = Checker()
    depth = 10 if arguments.quick else 14

    for eps in (+1, -1):
        root = ROOTS[eps]
        tag = f'eps={eps:+d}'
        nodes = build_tree(root, eps, depth)
        e_nodes = [n for n in nodes if n[2] == 'E']
        o_nodes = [n for n in nodes if n[2] == 'O']

        checker.check(f'[{tag}] labels genuine: forward map returns '
                      f'every child to its parent ({len(e_nodes)} E '
                      f'+ {len(o_nodes)} O edges)',
                      all(forward(lbl, eps) == plbl
                          for lbl, s, k, plbl, ps in nodes
                          if k != 'root'))
        checker.check(f'[{tag}] Lemma-S branch saturated: '
                      's(O) == (2/3)(s + C1) at every O-edge',
                      all(s == Fraction(2, 3) * (ps + C1)
                          for lbl, s, k, plbl, ps in o_nodes))
        checker.check(f'[{tag}] 2-Lipschitz (equality at E) and size '
                      'floor s >= 2 C1 = 6',
                      all(s == 2 * ps
                          for lbl, s, k, plbl, ps in e_nodes)
                      and all(s <= 2 * ps
                              for lbl, s, k, plbl, ps in o_nodes)
                      and all(s >= 2 * C1
                              for lbl, s, k, plbl, ps in nodes))
        checker.check(f'[{tag}] (D1)/(D2) windows in s~: E slack '
                      'exactly 2 C1, O saturated at (2/3)s~ + (4/3)C1',
                      all(s + 2 * C1 == 2 * (ps + 2 * C1) - 2 * C1
                          for lbl, s, k, plbl, ps in e_nodes)
                      and all(s + 2 * C1 == Fraction(2, 3) * (ps + 2 * C1)
                              + Fraction(4, 3) * C1
                              for lbl, s, k, plbl, ps in o_nodes))
        checker.check(f'[{tag}] SL(i) upper face violated by exactly '
                      '(2/3)C1 = 2 at every O-edge',
                      all(s - Fraction(2, 3) * ps == Fraction(2, 3) * C1
                          for lbl, s, k, plbl, ps in o_nodes))
        gap = Fraction(2, 3) * C1 + Fraction(eps, 3)
        checker.check(f'[{tag}] additive gap vs genuine law == '
                      f'(2/3)C1 + eps/3 = {gap}',
                      all(s - Fraction(2 * ps - eps, 3) == gap
                          for lbl, s, k, plbl, ps in o_nodes))
        r_floor = min(Fraction(S0, root), 2 * C1)
        mono = (eps != +1
                or all(Fraction(s, lbl) >= Fraction(ps, plbl)
                       for lbl, s, k, plbl, ps in nodes
                       if k != 'root'))
        checker.check(f'[{tag}] ratio floor s/label >= '
                      f'min(S0/u0, 2C1) = {r_floor} on the box'
                      + ('; monotone along edges' if eps == +1 else '')
                      + f'; labels distinct ({len(nodes)} nodes)',
                      all(Fraction(s, lbl) >= r_floor
                          for lbl, s, k, plbl, ps in nodes)
                      and mono
                      and len({lbl for lbl, s, k, plbl, ps in nodes})
                      == len(nodes))
        checker.check(f'[{tag}] THE FENCE: root {root} is '
                      'non-periodic (exact cycle detection)',
                      root not in eventual_cycle(root, eps))

    # ------------- refutation of the unfenced form (door walling)
    checker.check('unfenced refuters: all five eps = -1 roots '
                  '{10,34,68,82,136} are periodic',
                  all(r in eventual_cycle(r, -1)
                      for r in PERIODIC_MINUS))
    checker.check('lap slopes contract: root 10 lap = 8/9; roots '
                  '34/68/82/136 lap = 2048/2187 (both < 1)',
                  lap_slope(10, -1) == Fraction(8, 9)
                  and all(lap_slope(r, -1) == Fraction(2048, 2187)
                          for r in [34, 68, 82, 136])
                  and Fraction(8, 9) < 1
                  and Fraction(2048, 2187) < 1)
    checker.check('u0 = 2 at eps = +1 is periodic (cycle {1, 2})',
                  2 in eventual_cycle(2, +1)
                  and sorted(eventual_cycle(2, +1)) == [1, 2])
    tree10 = build_tree(10, -1, 4)
    checker.check('injectivity fails at periodic root: backward tree '
                  'from 10 (eps = -1) revisits label 10',
                  sum(1 for lbl, s, k, plbl, ps in tree10
                      if lbl == 10) >= 2)

    # ---------------------------------------- drift and placements
    g = Fraction(2, 3) * C1 + Fraction(1, 3)
    ok = True
    for d0 in (Fraction(-100), Fraction(0), Fraction(100)):
        d, prev = d0, abs(d0 - 3 * g)
        for _ in range(60):
            d = Fraction(2, 3) * d + g
            if abs(d - 3 * g) != Fraction(2, 3) * prev:
                ok = False
                break
            prev = abs(d - 3 * g)
    checker.check('O-chain drift recursion: |d - 3g| contracts by '
                  'exactly 2/3 per step (60 iterations, 3 starts)',
                  ok)
    checker.check('breakage-zone placements: 2^63 > 3^32; '
                  '31/16 < 63/32 < 2; 2 - 63/32 = 1/32 < 1/16',
                  2 ** 63 > 3 ** 32
                  and Fraction(31, 16) < Fraction(63, 32) < 2
                  and 2 - Fraction(63, 32) == Fraction(1, 32)
                  < Fraction(1, 16))

    return checker.finish()


if __name__ == '__main__':
    sys.exit(main())
