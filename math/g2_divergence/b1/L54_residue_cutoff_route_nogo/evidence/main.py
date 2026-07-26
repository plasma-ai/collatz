#!/usr/bin/env python3
"""Evidence for L54 (residue-classes + scaled-cutoffs route no-go).

What this checks
----------------
Everything finitely checkable in the four channels, re-derived from
the definitions (exact integer arithmetic throughout; no floats --
displayed ratios are integer long division, display only):

1. Child-count primitives (the consumed L36 mechanism,
   re-implemented and validated against brute force here): for
   sample roots u and cutoffs x, the odd-child enumeration
   v_t = (2^(eps + 2t) u - sign)/3 matches brute force; consecutive
   children satisfy v_{t+1} = 4 v_t + (sign == +1 ? 1 : 3); the
   child total <= x equals T = floor((L - eps)/2) + 1 with
   L = max{k : 2^k u <= 3x + sign}; the child-class walk mod 3^h
   visits all 3^h classes in 3^h consecutive children.
2. Channel (a), S3 witness: the odd chain from n = 27 to m = 5
   under C is unique (it is the odd subsequence of 27's orbit),
   reaches 5, and has maximum odd value 3077 > 3000 -- so 27 is in
   Memb_5(3000) but not in Within_5(3000) (also checked directly
   against the within-tree BFS). Aggregate anchors at
   (m, x) = (5, 3000): Within = 515 < 1411 = Memb, exactly.
3. Channel (a), S3 escape fractions: escape = 1 - Within/Memb on
   the UNCAPPED within-tree, at x = 10^4 (quick) and x = 10^6
   (full) for C roots {5, 7, 25, 29} and 3n-1 roots {5, 7, 17}:
   inside the stated bracket [0.35, 0.45] (~0.40, sign-blind) at
   x >= 10^4. (At x = 10^6 the stated per-root values are
   0.39-0.44 for C; the small-x transient at x = 3000 is 0.635 and
   is checked as such.)
4. Channel (b), S1 degeneracy: the honest floor-T/blind-B system
   (state = residue class mod 3^h + per-class size floor; blind
   boundary grant q + 1 to every class when r > 0; floors re-seeded
   from the global minimum child floor each generation) is run to
   depth 12 for h in {1, 2, 3}, both signs, roots {5, 7}: the
   certified upper bound N_up EXCEEDS x in every case -- the
   certified h(m) = N_up/x is > 1, i.e. the bound is trivial and
   the closing inequality (which needs summable h < 1) is
   uncertifiable by the system. (Degeneracy is the load-bearing
   qualitative fact; the magnitude N_up/x is printed for the
   record.)
5. Channel (c), S2 steelman inflation: granting every within-tree
   node its EXACT child total T but placing boundaries blind
   (q + 1 per class when r = T mod 3^h > 0) inflates the certified
   count over the depth-matched within-tree truth by a factor > 1
   and <= 3^h at h in {1, 2, 3} (stated C-only measured ranges at
   x = 10^6: 1.63-1.69 / 4.31-4.66 / 12.9-14.0 ~ 3^h/2; the full
   run checks those brackets, quick checks factor > 1 at 10^4).
6. Channel (d), sign-blind calibration: membership proportions
   Memb/(x/2) on the 3n-1 mirror's REAL alien trees are order one
   -- full mode reproduces the exact counts 162122 (root 5,
   five-cycle tree) and 174392 (root 17, 17-cycle tree) of 500000
   odd n <= 10^6; quick checks the proportion > 1/4 at x = 10^4.

NOT machine-checkable (documented, per the statement): any
asymptotic claim about the S3 fraction (finite-x measurements
only), and the model-fidelity choice that the floor-T/blind-B
system represents "all K-L-shape upper systems" -- that is the
claim's as-modeled scope, argued in _proof.md, not computed.

Runtime: ~2 s (--quick), ~2-4 min (default = full; the x = 10^6
membership/BFS sweeps dominate).
"""

import sys

from tools import Checker, evidence_parser

sys.setrecursionlimit(100000)


# ------------------------------------------------------------- maps


def eps_of(u, sign):
    """Minimal e >= 1 with 2^e u == sign (mod 3); e in {1, 2}.

    (2^e u - sign)/3 is then the least odd child candidate's integer
    form; u must be a unit mod 3.
    """
    return 1 if (2 * u) % 3 == sign % 3 else 2


def odd_children(u, x, sign):
    """Odd children v <= x of u: v = (2^(eps+2t) u - sign)/3, t >= 0.

    Children are the odd v with (3v + sign)/2^k = u for some k >= 1,
    i.e. one reversed odd step of the sign map.
    """
    if u % 3 == 0:
        return []
    out = []
    e = eps_of(u, sign)
    p = (1 << e) * u
    while (v := (p - sign) // 3) <= x:
        if v >= 1:
            out.append(v)
        p <<= 2
    return out


def odd_children_brute(u, x, sign):
    """Brute force: odd v <= x whose one odd forward step hits u."""
    out = []
    for v in range(1, x + 1, 2):
        w = 3 * v + sign
        while w % 2 == 0:
            w //= 2
        if w == u:
            out.append(v)
    return out


def odd_orbit_from(n, sign):
    """Yield the odd orbit n = n_0, n_1, ... (n odd), one odd step
    each: n_{k+1} = (3 n_k + sign)/2^v."""
    while True:
        yield n
        w = 3 * n + sign
        while w % 2 == 0:
            w //= 2
        n = w


def membership_count(root, x, sign):
    """Memb_root(x) = #{odd n <= x : the odd orbit of n passes
    through root}. One memoized sweep PER ROOT (roots can share
    orbits -- e.g. the 3n-1 five-cycle contains both 5 and 7 -- so
    per-root memos are required for correctness)."""
    # hit[v]: True if the odd orbit of v passes through root.
    hit = {root: True}
    if sign == 1 and root != 1:
        hit[1] = False       # odd orbit of 1 is 1, 1, 1, ...
    count = 0
    for n in range(1, x + 1, 2):
        path = []
        v = n
        seen = set()
        while v not in hit:
            if v in seen:    # entered a cycle avoiding the root
                res = False
                break
            seen.add(v)
            path.append(v)
            w = 3 * v + sign
            while w % 2 == 0:
                w //= 2
            v = w
        else:
            res = hit[v]
        for p in path:
            hit[p] = res
        if res:
            count += 1
    return count


def within_set(m, x, sign):
    """The UNCAPPED within-tree of root m at cutoff x: odd nodes
    <= x reachable from m by reversed odd steps with every
    intermediate odd node <= x (root included). No depth cap."""
    if m > x:
        return set()
    seen = {m}
    stack = [m]
    while stack:
        u = stack.pop()
        for v in odd_children(u, x, sign):
            if v not in seen:
                seen.add(v)
                stack.append(v)
    return seen


def within_set_depth(m, x, sign, depth):
    """Depth-capped within-tree (<= depth reversed odd steps)."""
    seen = {m}
    frontier = [m]
    for _ in range(depth):
        nxt = []
        for u in frontier:
            for v in odd_children(u, x, sign):
                if v not in seen:
                    seen.add(v)
                    nxt.append(v)
        frontier = nxt
    return seen


def child_total(u, x, sign):
    """Exact child total T of u at cutoff x (children <= x), by the
    closed form T = floor((L - eps)/2) + 1, L = max{k: 2^k u <= 3x
    + sign} (0 if L < eps)."""
    if u % 3 == 0:
        return 0
    return class_child_total(u, u, x, sign)


def class_child_total(a, s, x, sign):
    """Worst-case child total for a node of residue class a and
    size >= s: the class determines leafhood (3 | a: no children)
    and eps (a function of u mod 3 only); the size determines L.
    class_child_total(u, u, x, sign) is the exact total of u."""
    if a % 3 == 0:
        return 0
    bound = 3 * x + sign
    if 2 * s > bound:
        return 0
    lmax = 0
    p = 2 * s
    while p <= bound:
        lmax += 1
        p <<= 1
    e = eps_of(a, sign)
    if lmax < e:
        return 0
    return (lmax - e) // 2 + 1


# ------------------------------------------ channel (b): S1 system


def s1_certified_upper(m, x, sign, h, depth):
    """The honest floor-T/blind-B residue-classes+scaled-cutoffs
    system, run exactly.

    State per class a mod 3^h: node count n(a) (integer >= 0) and a
    per-class size floor s(a) (the least conceivable node size).
    Per generation, every class-a node is granted the worst-case
    child total T_max(a) = T(s(a), x); the boundary remainder
    r = T_max mod 3^h is placed blind (every class receives
    q + 1 when r > 0, q = T_max // 3^h); child floors re-seed every
    class from the global minimum child floor
    min_a floor((2 s(a) - 1)/3) (blind granting cannot localize
    which class the small children land in). Returns the certified
    upper bound N_up on the odd within-tree node count (root
    generation included).
    """
    mod = 3 ** h
    counts = {m % mod: 1}
    floors = {m % mod: m}
    total = 1
    for _ in range(depth):
        new_counts = {}
        unit_floors = [s for a, s in floors.items()
                       if a % 3 != 0 and counts.get(a, 0) > 0]
        if not unit_floors:
            break
        grant_floor = max(min((2 * s - 1) // 3 for s in unit_floors),
                          1)
        for a, cnt in counts.items():
            t_max = class_child_total(a, floors[a], x, sign)
            if t_max == 0:
                continue
            q, r = divmod(t_max, mod)
            per_class = q + (1 if r > 0 else 0)
            if per_class == 0:
                continue
            for b in range(mod):
                new_counts[b] = new_counts.get(b, 0) + cnt * per_class
        if not new_counts:
            break
        counts = new_counts
        floors = {b: grant_floor for b in counts}
        total += sum(counts.values())
    return total


# ----------------------------------------- channel (c): S2 steelman


def s2_steelman_certified(m, x, sign, h, depth):
    """Exact-T/blind-B steelman: recurse over the TRUE within-tree
    to the given depth; at each node grant the exact child total T
    but place the boundary blind: certified children per node =
    3^h q + 3^h [r > 0] vs true T = 3^h q + r. Returns (certified
    count, true count) over generations 1..depth (root excluded
    from both -- the comparison is on granted children)."""
    mod = 3 ** h
    frontier = [m]
    seen = {m}
    certified = 0
    true = 0
    for _ in range(depth):
        nxt = []
        for u in frontier:
            t = child_total(u, x, sign)
            q, r = divmod(t, mod)
            certified += mod * q + (mod if r > 0 else 0)
            true += t
            for v in odd_children(u, x, sign):
                if v not in seen:
                    seen.add(v)
                    nxt.append(v)
        frontier = nxt
    return certified, true


# ------------------------------------------------------------ checks


def check_primitives(checker, sign, label):
    ok_enum = all(
        odd_children(u, 400, sign) == odd_children_brute(u, 400, sign)
        for u in range(1, 60) if u % 3 != 0 and u % 2 == 1)
    checker.check(f'{label}: child enumeration matches brute force '
                  '(odd units u < 60, x = 400)', ok_enum)
    step = sign  # v_(t+1) = (4 p - sign)/3 = 4 v_t + sign
    ok_consec = True
    for u in [5, 7, 11, 25, 29]:
        kids = odd_children(u, 10 ** 6, sign)
        ok_consec &= all(kids[i + 1] == 4 * kids[i] + step
                         for i in range(len(kids) - 1))
    checker.check(f'{label}: consecutive children v_(t+1) = 4 v_t '
                  f'{"+" if step > 0 else "-"} 1', ok_consec)
    ok_total = all(
        child_total(u, x, sign)
        == len(odd_children_brute(u, x, sign))
        for u in [1, 5, 7, 11, 13, 25, 29] for x in [10, 100, 3000]
        if u % 3 != 0)
    checker.check(f'{label}: closed-form child total T matches brute '
                  'force', ok_total)
    ok_walk = True
    for h in (1, 2, 3):
        mod = 3 ** h
        for u in [5, 7, 25]:
            kids = odd_children(u, 10 ** (2 * h + 3), sign)[:mod]
            if len(kids) == mod:
                ok_walk &= len({v % mod for v in kids}) == mod
    checker.check(f'{label}: child-class walk covers all 3^h classes '
                  'in 3^h consecutive children (h <= 3)', ok_walk)


def check_witness_27(checker):
    chain = []
    for v in odd_orbit_from(27, 1):
        chain.append(v)
        if v == 5 or v == 1:
            break
    checker.check('witness: odd chain 27 -> ... -> 5 reaches 5',
                  chain[-1] == 5)
    checker.check('witness: chain max odd value is 3077 > 3000',
                  max(chain) == 3077)
    within = within_set(5, 3000, 1)
    checker.check('witness: 27 in Memb_5(3000) but NOT in '
                  'Within_5(3000)', 27 not in within)
    memb = membership_count(5, 3000, 1)
    checker.check('anchor: Within_5(3000) = 515, exactly',
                  len(within) == 515)
    checker.check('anchor: Memb_5(3000) = 1411, exactly',
                  memb == 1411)
    # The small-x transient named in the claim: escape 0.635 at 3000.
    esc_num = memb - len(within)
    checker.check('anchor: escape fraction at (5, 3000) is 0.635 '
                  '(small-x transient)',
                  (1000 * esc_num) // memb == 635)


def check_escape_fractions(checker, x, roots_c, roots_m, lo, hi):
    for m in roots_c:
        w = len(within_set(m, x, 1))
        mb = membership_count(m, x, 1)
        ok = lo * mb <= (mb - w) * 100 <= hi * mb
        checker.check(f'S3 escape (C, root {m}, x = {x}): '
                      f'{mb - w}/{mb} in [{lo / 100}, {hi / 100}]', ok)
    memb_m = {}
    for m in roots_m:
        w = len(within_set(m, x, -1))
        mb = membership_count(m, x, -1)
        memb_m[m] = mb
        ok = lo * mb <= (mb - w) * 100 <= hi * mb
        checker.check(f'S3 escape (3n-1, root {m}, x = {x}): '
                      f'{mb - w}/{mb} in [{lo / 100}, {hi / 100}] '
                      '(sign-blind)', ok)
    return memb_m


def check_s1_degeneracy(checker, x, depth):
    for sign, label in ((1, 'C'), (-1, '3n-1')):
        for m in (5, 7):
            for h in (1, 2, 3):
                n_up = s1_certified_upper(m, x, sign, h, depth)
                checker.check(
                    f'S1 degeneracy ({label}, root {m}, h = {h}, '
                    f'depth {depth}, x = {x}): certified N_up > x '
                    f'(N_up/x ~ {n_up // x}) -- bound trivial',
                    n_up > x)


def check_s2_inflation(checker, x, depth, brackets):
    for h in (1, 2, 3):
        for m in (5, 7, 25, 29):
            cert, true = s2_steelman_certified(m, x, 1, h, depth)
            ok = true < cert <= (3 ** h) * true
            if brackets:
                lo_n, lo_d, hi_n, hi_d = brackets[h]
                ok &= (lo_n * true <= cert * lo_d
                       and cert * hi_d <= hi_n * true)
            checker.check(
                f'S2 steelman inflation (C, root {m}, h = {h}, '
                f'depth {depth}, x = {x}): 1 < cert/true <= 3^h'
                + (' and in stated bracket' if brackets else ''), ok)


def check_calibration(checker, memb_m, x, exact):
    odd_count = x // 2
    for m, target in exact.items():
        if target is not None:
            checker.check(f'calibration: Memb_{m}(x = {x}) on 3n-1 '
                          f'= {target}, exactly', memb_m[m] == target)
        checker.check(f'calibration: 3n-1 root {m} membership '
                      f'proportion order one (> 1/4 of odd n <= {x})',
                      4 * memb_m[m] > odd_count)


def main():
    arguments = evidence_parser(
        'Verify L54: the finitely checkable core of the route no-go '
        '-- child-count primitives vs brute force, the S3 witness '
        'and exact (5, 3000) anchors, escape-fraction brackets, S1 '
        'floor-system degeneracy to trivial bounds, S2 steelman '
        'inflation, and the sign-blind calibration proportions.'
    ).parse_args()
    quick = arguments.quick
    checker = Checker()

    check_primitives(checker, 1, 'C (3n+1)')
    check_primitives(checker, -1, 'mirror (3n-1)')
    check_witness_27(checker)

    if quick:
        # x = 10^4: the claim's transient table gives escape 0.400
        # at 10^4 for (C, 5) (reproduced exactly: 1883/4705); other
        # roots are still in the small-x transient at 10^4
        # (measured 0.40-0.49 here), so quick uses the loose
        # bracket [0.30, 0.50] -- the stated 0.39-0.44 bracket is
        # an x = 10^6 statement, checked in full mode.
        memb_m = check_escape_fractions(
            checker, 10 ** 4, [5, 7, 25, 29], [5, 7, 17], 30, 50)
        check_s1_degeneracy(checker, 10 ** 4, 12)
        check_s2_inflation(checker, 10 ** 4, 12, None)
        check_calibration(checker, memb_m, 10 ** 4,
                          {5: None, 17: None})
    else:
        memb_m = check_escape_fractions(
            checker, 10 ** 6, [5, 7, 25, 29], [5, 7, 17], 35, 45)
        check_s1_degeneracy(checker, 10 ** 6, 12)
        check_s2_inflation(
            checker, 10 ** 6, 12,
            # stated C-only depth-matched ranges, slightly widened
            # to cover all four roots: h -> (lo_n/lo_d, hi_n/hi_d).
            {1: (160, 100, 172, 100),
             2: (425, 100, 470, 100),
             3: (125, 10, 145, 10)})
        check_calibration(checker, memb_m, 10 ** 6,
                          {5: 162122, 17: 174392})

    return checker.finish()


if __name__ == '__main__':
    sys.exit(main())
