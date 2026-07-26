#!/usr/bin/env python3
"""Evidence for L40 (root-uniform predecessor pressure).

What this checks
----------------
1. The two load-bearing certificates, as pure integer comparisons:
   Cert-1: 2^14 <= 3^9 (the tree-rate certificate (64/3)^(9/40) <= 2)
   and Cert-2: 22^9 <= 2^80 (the trivial-range certificate
   22^(9/40) < 4).
2. Certificate frontier: the tree-rate certificate
   (64/3)^(p/q) <= 2 <=> 2^(6p - q) <= 3^p holds at theta = 9/40 and
   must FAIL at 29/128 = 0.22656... (just above the accounting's true
   cap 1/log2(64/3) = 0.22649...) -- a too-high exponent is rejected.
3. Lemma A (inverse step), exhaustively for z <= N: the C-preimage
   set of z, found by brute forward scan, equals {2z} for
   z != 4 (mod 6) and {2z, (z-1)/3} with (z-1)/3 odd for
   z == 4 (mod 6).
4. Lemma B(i), exhaustively for fertile q <= N: the branch-node
   exponents on the ray {2^k q} form {k0, k0+2, ...} with k0 given
   by the mod-6 table (k0 <= 2). Lemma B(ii), sterile q: no branch
   nodes on the ray, and the exact count P_q(x) = floor(log2(x/q))+1
   verified against a brute predecessor sweep.
5. Lemma D (mod-9 window), exhaustively for branch nodes z <= N: the
   three odd children of z, 4z, 16z realize the residues mod 3 once
   each -- exactly one sterile, two fertile in distinct nonzero
   classes.
6. Lemma E (embedded binary subtree) for a battery of fertile odd
   roots: the designated-children tree to depth D has exactly 2^d
   DISTINCT values at each level d, every value V satisfies the size
   bound 3^d V <= 64^d r (pure integers), and every value's forward
   C-orbit hits the root.
7. The theorem end-to-end at real-x resolution: for each root m in a
   battery of fertile roots (odd, even, and trivial-cycle members),
   enumerate Pred(m) cap [1, X] by forward sweep, then check
   P_m(x) >= (1/4)(x/m)^(9/40) for ALL real x in [m, X] via the
   arrival-point reduction -- P_m is a step function jumping at the
   sorted arrivals p_1 < p_2 < ... (which may include predecessors
   BELOW m, e.g. 3 in Pred(5); they count toward P_m), so on each
   interval [p_i, p_{i+1}) meeting [m, X] the count is the constant i
   and the floor is increasing, and the pure-integer check
   (4i)^40 m^9 >= p_{i+1}^9 at every consecutive pair with
   p_{i+1} > m (plus the tail at X) covers every real x. Membership
   uses forward orbits (an undercount would only make the check
   harder, so passing is a-fortiori valid).
8. Sterile-root failure control (the dichotomy is real): for m = 3
   and m = 9, P_m follows the exact logarithmic law of Lemma B(ii),
   and the CLAIMED power floor is violated at large x (checked as
   pure integers at x = m 2^60) -- the hypothesis 3 nmid m is
   load-bearing, not cosmetic.
9. Even-root and trivial-cycle sanity: Pred(4) cap [1, X] equals
   Pred(1) cap [1, X] on the nose (trivial cycle), and
   P_8(X) = X - 3 (every n except {1, 2, 4} passes through 8).
10. 3n-1 mirror control (the window algebra is sign-blind): for the
    twin map (n/2 even, 3n-1 odd), the inverse-step algebra puts the
    odd preimage (z+1)/3 exactly at z == 2 (mod 6), and the mod-9
    window at branch nodes z, 4z, 16z realizes the residues mod 3
    once each -- bit-identical fertility split (checked exhaustively
    for z <= N).

Exact integer arithmetic only; no floats. Deterministic.
Exit 0 iff all checks pass.

Runtime: ~0.2 s (--quick), ~3 s (default = full; the cost is the
forward-sweep enumeration of Pred(m) up to X = 2^18 for seven roots).
"""

import sys

from tools import Checker, c_step, evidence_parser

# ------------------------------------------------------------- maps


def preimages(z, b=1):
    """C-preimages of z in Z+ for the map (n/2 even, 3n+b odd):
    always 2z, plus the odd child when it exists (Lemma A and its
    3n-1 mirror)."""
    out = [2 * z]
    child, rem = divmod(z - b, 3)
    if rem == 0 and child > 0 and child % 2 == 1:
        out.append(child)
    return out


def is_branch(z, b=1):
    """Branch node: z has an odd preimage. For b=1: z == 4 (mod 6);
    for b=-1: z == 2 (mod 6)."""
    return z % 6 == (4 if b == 1 else 2)


def reaches(n, m, cache, cap=10**4):
    """Does the C-orbit of n hit m? Memoized on orbit values.
    Exhaustion counts as False (undercount: a-fortiori valid for
    lower-bound checks)."""
    path = []
    v = n
    for _ in range(cap):
        if v == m:
            hit = True
            break
        if v in cache:
            hit = cache[v]
            break
        path.append(v)
        if v == 1 and m not in (1, 2, 4):
            hit = False
            break
        v = c_step(v)
    else:
        hit = False
    for u in path:
        cache[u] = hit
    return hit


def predecessor_arrivals(m, x_max):
    """Sorted list of Pred(m) cap [1, x_max] by forward sweep."""
    cache = {}
    return [n for n in range(1, x_max + 1) if reaches(n, m, cache)]


# ------------------------------------------------------------ checks


def tree_rate_cert_holds(p, q):
    """(64/3)^(p/q) <= 2  <=>  2^(6p - q) <= 3^p, pure integers."""
    return 2 ** (6 * p) <= 3**p * 2**q


def check_certificates(checker):
    checker.check('Cert-1: 2^14 <= 3^9', 2**14 <= 3**9,
                  f'{2**14} <= {3**9}')
    checker.check('Cert-2: 22^9 <= 2^80', 22**9 <= 2**80,
                  f'{22**9} <= {2**80}')
    checker.check('frontier: tree-rate certificate holds at 9/40',
                  tree_rate_cert_holds(9, 40))
    checker.check('frontier: tree-rate certificate FAILS at 29/128',
                  not tree_rate_cert_holds(29, 128),
                  '2^46 > 3^29: the accounting caps below 29/128')


def check_lemma_a(checker, n_max):
    brute = {z: set() for z in range(1, n_max + 1)}
    for n in range(1, 2 * n_max + 1):
        z = c_step(n)
        if z <= n_max:
            brute[z].add(n)
    ok = True
    for z in range(1, n_max + 1):
        formula = set(preimages(z))
        if not is_branch(z):
            formula = {2 * z}
        if brute[z] != formula or (
                is_branch(z) and (z - 1) // 3 not in brute[z]):
            ok = False
            break
    checker.check(f'Lemma A: preimage formula exhaustive, z <= {n_max}',
                  ok)


K0_TABLE = {4: 0, 2: 1, 1: 2, 5: 1}


def check_lemma_b(checker, n_max, sterile_roots, k_top=30):
    ok_fertile = True
    for q in range(1, n_max + 1):
        if q % 3 == 0:
            continue
        hits = [k for k in range(k_top) if (2**k * q) % 6 == 4]
        if hits != list(range(K0_TABLE[q % 6], k_top, 2)):
            ok_fertile = False
            break
    checker.check(f'Lemma B(i): k0 table and 2-progression, fertile '
                  f'q <= {n_max}', ok_fertile)

    ok_sterile = True
    for q in sterile_roots:
        if any((2**k * q) % 6 == 4 for k in range(k_top)):
            ok_sterile = False
        x = q * 2**12 + 5
        arrivals = predecessor_arrivals(q, x)
        expected = [q * 2**k for k in range(13)]
        if arrivals != [v for v in expected if v <= x]:
            ok_sterile = False
        count, threshold = 0, q
        while threshold * 2 <= x:
            threshold *= 2
            count += 1
        if len(arrivals) != count + 1:
            ok_sterile = False
    checker.check('Lemma B(ii): sterile rays -- no branch nodes, exact '
                  'log count P_q(x) = floor(log2(x/q)) + 1', ok_sterile)


def check_window(checker, n_max, b=1):
    """Lemma D and its 3n-1 mirror: children of z, 4z, 16z realize
    the residues mod 3 once each at every branch node z <= n_max."""
    start = 4 if b == 1 else 2
    ok = True
    for z in range(start, n_max + 1, 6):
        residues = sorted(((mult * z - b) // 3) % 3
                          for mult in (1, 4, 16))
        if residues != [0, 1, 2]:
            ok = False
            break
    name = 'Lemma D: mod-9 window' if b == 1 else \
        '3n-1 mirror: window algebra sign-blind'
    checker.check(f'{name}, branch z <= {n_max}', ok)


def designated_children(w):
    """The two fertile odd children of fertile odd w among the three
    smallest branch nodes on its ray (Lemmas B(i), D)."""
    k0 = K0_TABLE[w % 6]
    kids = []
    for i in range(3):
        z = 2 ** (k0 + 2 * i) * w
        u = (z - 1) // 3
        if u % 3 != 0:
            kids.append(u)
    return kids


def check_lemma_e(checker, roots, depth):
    ok = True
    for r in roots:
        level = [r]
        for d in range(1, depth + 1):
            level = [u for w in level for u in designated_children(w)]
            if len(level) != 2**d or len(set(level)) != 2**d:
                ok = False
            if not all(3**d * v <= 64**d * r for v in level):
                ok = False
        cache = {}
        if not all(reaches(v, r, cache) for v in set(level)):
            ok = False
    checker.check(f'Lemma E: binary subtree to depth {depth}, roots '
                  f'{roots} -- 2^d distinct values, size bound, '
                  'membership', ok)


def check_theorem(checker, roots, x_max):
    """P_m(x) >= (1/4)(x/m)^(9/40) for all real x in [m, x_max] via
    arrival points: on [p_i, p_{i+1}) the count is i, so it suffices
    that (4i)^40 m^9 >= p_{i+1}^9 for every i, plus the tail at
    x_max."""
    for m in roots:
        arrivals = predecessor_arrivals(m, x_max)
        ok = m in arrivals  # P_m(m) >= 1; sub-m predecessors may precede
        for i in range(1, len(arrivals)):
            if arrivals[i] <= m:
                continue  # interval below the claim's range x >= m
            if (4 * i) ** 40 * m**9 < arrivals[i] ** 9:
                ok = False
                break
        if (4 * len(arrivals)) ** 40 * m**9 < x_max**9:
            ok = False
        checker.check(f'theorem: floor holds for all real x in '
                      f'[{m}, {x_max}], root m = {m} '
                      f'(P = {len(arrivals)})', ok)


def check_sterile_failure(checker):
    ok = True
    for m in (3, 9):
        count = 61  # P_m(m * 2^60) = floor(log2(2^60)) + 1, Lemma B(ii)
        x9 = (m * 2**60) ** 9
        if not x9 > (4 * count) ** 40 * m**9:
            ok = False
    checker.check('sterile control: power floor VIOLATED at x = m 2^60 '
                  'for m = 3, 9 (log count loses to the power)', ok)


def check_cycle_roots(checker, x_max):
    cache1, cache4, cache8 = {}, {}, {}
    pred1 = [n for n in range(1, x_max + 1) if reaches(n, 1, cache1)]
    pred4 = [n for n in range(1, x_max + 1) if reaches(n, 4, cache4)]
    checker.check(f'trivial cycle: Pred(4) = Pred(1) on [1, {x_max}]',
                  pred1 == pred4)
    p8 = sum(1 for n in range(1, x_max + 1) if reaches(n, 8, cache8))
    checker.check(f'even root: P_8({x_max}) = {x_max} - 3',
                  p8 == x_max - 3)


def main():
    arguments = evidence_parser(
        'Verify L40: root-uniform predecessor pressure on the charter '
        'map C.').parse_args()
    quick = arguments.quick
    checker = Checker()

    n_max = 3_000 if quick else 60_000
    depth = 8 if quick else 12
    tree_roots = [1, 5, 7] if quick else [1, 5, 7, 11, 25, 995]
    theorem_roots = [5, 7] if quick else [1, 4, 5, 7, 8, 11, 25]
    sterile_roots = (3, 9) if quick else (3, 9, 15, 21)
    x_max = 2**13 if quick else 2**18
    cycle_x = 2**12 if quick else 2**16

    check_certificates(checker)
    check_lemma_a(checker, n_max)
    check_lemma_b(checker, n_max, sterile_roots)
    check_window(checker, n_max, b=1)
    check_window(checker, n_max, b=-1)
    check_lemma_e(checker, tree_roots, depth)
    check_theorem(checker, theorem_roots, x_max)
    check_sterile_failure(checker)
    check_cycle_roots(checker, cycle_x)

    return checker.finish()


if __name__ == '__main__':
    sys.exit(main())
