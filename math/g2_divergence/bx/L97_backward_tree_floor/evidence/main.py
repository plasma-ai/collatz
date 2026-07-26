#!/usr/bin/env python3
"""Evidence for L97 (backward tree floor).

What this checks
----------------
1. The mod-9 steering tables, entry by entry, both signs: 2 is a
   primitive root mod 9 (order 6) and mod 27 (order 18); doubling
   is the single 6-cycle [1, 2, 4, 8, 7, 5] on the units and
   preserves divisibility by 3; the O-enabled unit classes are
   {2, 5, 8} (eps = +1) and {1, 4, 7} (eps = -1); the odd-child
   labels (2a - eps)/3 mod 3 give live-parent sets L(+1) = {2, 8}
   and L(-1) = {1, 7}; the worst doubling distance from a unit to
   the live set is exactly 3 for both signs (attained at 7, resp.
   2).
2. Root certificates: 8 -> 4 -> 2 -> 1 under genuine T; the three
   T_minus cycles are pairwise disjoint (15 elements total); the
   roots 2, 14, 50 are off-cycle, unit-label, and map into their
   attractors in one step (T_minus: 2 -> 1, 14 -> 7, 50 -> 25).
3. The derived binary tree of the proof (Steps 1-3), constructed
   exactly to depth 12 for all four roots (genuine T from 8;
   T_minus from 2, 14, 50): every steering distance j <= 3, the
   steered vertex's label lies in L(eps), both children are genuine
   preimages of the right branch type (E even = 2w; O odd with
   T(O) = w), both unit-label, every level has exactly 2^d elements
   pairwise distinct and disjoint from all earlier levels, the
   size bound max(D_d) + 2 <= 16^d (u0 + 2) holds at every level,
   and every vertex of depth d forward-iterates back to u0 in
   <= 4d steps without revisiting itself (non-periodicity on the
   data).
4. The floor itself, by exact integer comparison on exactly
   computed ancestor sets: for each root, membership of every
   z <= M is decided by forward iteration (z is an ancestor iff its
   orbit hits the root before entering the attractor set), and at
   every checkpoint x the count satisfies
   (2 count)^4 * s~(u0) >= x, i.e. count >= (1/2)(x/s~)^(1/4) --
   plus a sanity margin showing the truth exceeds the floor by
   orders of magnitude.

Exact integer arithmetic only; deterministic. Exit 0 iff all checks
pass. Runtime: ~0.2 s (--quick), ~1 s (default = full).
"""

import sys

from tools import Checker, evidence_parser

TMINUS_CYCLES = frozenset(
    {1} | {5, 7, 10}
    | {17, 25, 37, 55, 82, 41, 61, 91, 136, 68, 34})

UNITS_MOD9 = (1, 2, 4, 8, 7, 5)  # the doubling 6-cycle, in order


def t_b(n, eps):
    """One j = 1 shortcut step with offset eps."""
    return n // 2 if n % 2 == 0 else (3 * n + eps) // 2


def live_set(eps):
    """Unit classes a mod 9 whose odd child (2a - eps)/3 is a unit
    mod 3 (live) -- computed from the definitions, not hard-coded."""
    live = set()
    for a in UNITS_MOD9:
        if a % 3 != (2 * eps) % 3:
            continue
        rep = (2 * a - eps) % 9
        if rep % 3 == 0 and (rep // 3) % 3 != 0:
            live.add(a)
    return live


def mult_order(g, m):
    o, v = 1, g % m
    while v != 1:
        v = (v * g) % m
        o += 1
    return o


# ------------------------------------------------------------- checks

def check_tables(checker):
    """Leg 1: the steering tables, both signs."""
    checker.check("1. order of 2 mod 9 is 6 (primitive root)",
                  mult_order(2, 9) == 6)
    checker.check("1. order of 2 mod 27 is 18 (primitive root)",
                  mult_order(2, 27) == 18)
    cycle_ok = all((2 * UNITS_MOD9[i]) % 9 == UNITS_MOD9[(i + 1) % 6]
                   for i in range(6))
    checker.check("1. doubling is the 6-cycle [1,2,4,8,7,5] on units",
                  cycle_ok)
    checker.check("1. doubling preserves 3 | label",
                  all((2 * a) % 3 == 0 for a in (0, 3, 6)))
    for eps, want_enabled, want_live, want_worst in (
            (1, {2, 5, 8}, {2, 8}, 7), (-1, {1, 4, 7}, {1, 7}, 2)):
        enabled = {a for a in UNITS_MOD9 if a % 3 == (2 * eps) % 3}
        checker.check(f"1. eps={eps:+d}: O-enabled units {want_enabled}",
                      enabled == want_enabled)
        live = live_set(eps)
        checker.check(f"1. eps={eps:+d}: live-parent set {want_live}",
                      live == want_live)
        dists = {}
        for a in UNITS_MOD9:
            v, d = a, 0
            while v not in live and d <= 8:
                v, d = (2 * v) % 9, d + 1
            dists[a] = d
        checker.check(
            f"1. eps={eps:+d}: worst steering distance 3, attained "
            f"at {want_worst}", max(dists.values()) == 3
            and dists[want_worst] == 3)


def check_roots(checker):
    """Leg 2: root certificates for the four applications."""
    checker.check("2. genuine T: 8 -> 4 -> 2 -> 1",
                  (t_b(8, 1), t_b(4, 1), t_b(2, 1)) == (4, 2, 1))
    c1, c2, c3 = {1}, {5, 7, 10}, {17, 25, 37, 55, 82, 41, 61, 91,
                                   136, 68, 34}
    checker.check("2. T_minus cycles pairwise disjoint, 15 elements",
                  len(c1 | c2 | c3) == 15
                  and all(t_b(n, -1) in c for c in (c1, c2, c3)
                          for n in c))
    ok = True
    for root, cyc in ((2, c1), (14, c2), (50, c3)):
        ok &= root not in TMINUS_CYCLES
        ok &= root % 3 != 0
        ok &= t_b(root, -1) in cyc
    checker.check("2. roots 2, 14, 50: off-cycle, unit-label, one "
                  "step into their attractors", ok)


def derived_tree(checker, u0, eps, depth):
    """Leg 3: build D_0..D_depth exactly as in _proof.md Steps 1-3
    and verify every invariant."""
    live = live_set(eps)
    levels = [[u0]]
    seen = {u0}
    ok_steer = ok_children = ok_count = ok_size = ok_return = True
    for d in range(depth):
        nxt = []
        for v in levels[-1]:
            w, j = v, 0
            while w % 9 not in live and j <= 8:
                w, j = 2 * w, j + 1
            ok_steer &= j <= 3 and w % 9 in live and w == 2 ** j * v
            e_child = 2 * w
            o_child = (2 * w - eps) // 3
            ok_children &= (2 * w - eps) % 3 == 0
            ok_children &= o_child % 2 == 1 and t_b(o_child, eps) == w
            ok_children &= e_child % 2 == 0 and t_b(e_child, eps) == w
            ok_children &= e_child % 3 != 0 and o_child % 3 != 0
            nxt += [e_child, o_child]
        d1 = d + 1
        ok_count &= len(nxt) == 2 ** d1 == len(set(nxt))
        ok_count &= not (set(nxt) & seen)
        seen |= set(nxt)
        ok_size &= max(nxt) + 2 <= 16 ** d1 * (u0 + 2)
        levels.append(nxt)
    for z in levels[-1]:
        path, n = [z], z
        while n != u0 and len(path) <= 4 * depth:
            n = t_b(n, eps)
            path.append(n)
        ok_return &= n == u0 and len(set(path)) == len(path)
    checker.check(f"3. eps={eps:+d}, root {u0}: steering j <= 3 into "
                  f"the live set at every vertex, depth {depth}",
                  ok_steer)
    checker.check(f"3. eps={eps:+d}, root {u0}: children are genuine "
                  f"preimages, right branch types, unit labels",
                  ok_children)
    checker.check(f"3. eps={eps:+d}, root {u0}: levels have exactly "
                  f"2^d distinct elements, disjoint across levels",
                  ok_count)
    checker.check(f"3. eps={eps:+d}, root {u0}: size bound "
                  f"max(D_d) + 2 <= 16^d (u0 + 2)", ok_size)
    checker.check(f"3. eps={eps:+d}, root {u0}: depth-{depth} "
                  f"vertices return to root in <= {4 * depth} steps, "
                  f"no revisits", ok_return)


def check_floor(checker, u0, eps, terminals, m_max):
    """Leg 4: the floor by exact integers on the true ancestor set."""
    anc = set()
    resolved = True
    for z in range(1, m_max + 1):
        n, done = z, False
        for _ in range(10 ** 4):
            if n == u0:
                anc.add(z)
                done = True
                break
            if n in terminals:
                done = True
                break
            n = t_b(n, eps)
        resolved &= done
    checker.check(f"4. eps={eps:+d}, root {u0}: every z <= {m_max} "
                  f"resolves", resolved)
    s_tilde = u0 + 2
    ok_floor = True
    margin = (0, 0)
    for x in range(s_tilde, m_max + 1, max(1, m_max // 16)):
        count = sum(1 for z in anc if z <= x)
        ok_floor &= (2 * count) ** 4 * s_tilde >= x
        margin = (count, x)
    checker.check(f"4. eps={eps:+d}, root {u0}: floor "
                  f"(2 count)^4 s~ >= x at every checkpoint "
                  f"(last: count {margin[0]} at x = {margin[1]})",
                  ok_floor)


# --------------------------------------------------------------- main

def main():
    arguments = evidence_parser(
        "Verify L97 (backward tree floor): steering tables, root "
        "certificates, the derived binary tree invariants, and the "
        "x^(1/4) floor on exact ancestor sets.").parse_args()
    quick = arguments.quick
    depth = 8 if quick else 12
    m_max = 10 ** 3 if quick else 10 ** 4

    checker = Checker()
    check_tables(checker)
    check_roots(checker)
    for u0, eps in ((8, 1), (2, -1), (14, -1), (50, -1)):
        derived_tree(checker, u0, eps, depth)
    check_floor(checker, 8, 1, {1, 2}, m_max)
    for root in (2, 14, 50):
        check_floor(checker, root, -1, TMINUS_CYCLES, m_max)
    return checker.finish()


if __name__ == "__main__":
    sys.exit(main())
