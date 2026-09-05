#!/usr/bin/env python3
"""Evidence for L96 (backward package BX).

What this checks
----------------
1. Preimage laws (BX1 + BX3), both signs, exhaustively: for genuine
   T (eps = +1) and T_minus (eps = -1), every x in range has exactly
   one even-type preimage, namely 2x, and an odd-type preimage
   exactly on the enabled class (x = 2 eps mod 3), where it is
   unique and equals (2x - eps)/3 -- verified against a brute-force
   preimage bucket, not against the formulas being tested.
2. Label laws (BX2 + Lemma A + Lemma B) for k <= 5 with the labels
   lambda_k(n) = n mod 3^k: E-step doubling, the odd forward law
   2 lambda_k(T y) = 3 lambda_k(y) + eps, the backward level-drop
   law lambda_(k-1)(O x) = (2 lambda_k(x) - eps)/3 including the
   divisibility-by-3 of the class representative, and enabledness of
   odd images.
3. Gauge (Lemma G) on data: the relabeling lambda' = 2 lambda turns
   T's BX(+1) data into BX(2) data -- the odd forward law holds with
   eps' = 2 and the enabled class is 2 eps' (mod 3) -- and turns
   T_minus's BX(-1) data into BX(1)-labeled data.
4. Threshold (Theorem M+(c)) at b = 5: the odd preimage exists on
   the enabled class x = 1 (mod 3) exactly for x >= (b + 3)/2 = 4;
   the one enabled point below (x = 1) has none.
5. Lemma C at b = 3: the odd-preimage-enabled set is exhaustively
   {x : 3 | x, x >= 3}; and the no-labeling contradiction is
   exhausted -- over both units eps and all 9 assignments of
   (lambda_1(3), lambda_1(6)), none satisfies BX3 at 3 and 6
   together with BX2's doubling at E(3) = 6.
6. Mixing (Theorem M+(e)) at j = 2, offsets b(1) = 5, b(3) = 1:
   (WD) and (Nd) verified; x = 4 and x = 5, in different classes
   mod 3, both have odd-type preimages (the existence-iff of BX3
   fails for the natural labels); and the uniqueness half holds --
   no point in range has two odd-type preimages.
7. Theorem D on exactly computed ancestor sets (arithmetic collapse,
   Level-M constants C1 = 1, s~ = n + 2): for genuine T at root 8
   and T_minus at root 2, membership decided by forward iteration
   (every scanned point resolves into the known attractor set), and
   (D1) f_{2a}^(k)(2x) >= f_a^(k)(x) plus (D2)
   F_{(2a-eps)/3}^(k-1)((2/3)x + 2) >= f_a^(k)(x) on enabled a,
   for k in {1, 2} over a grid of x -- with a count control
   confirming the ancestor sets are non-trivial.
8. Proposition S* on a finite truncation: in the two-sorted model
   (an initial segment of genuine T plus a ghost ray with
   T(g_i) = g_(i+1), pi = 1 on the ray), every ghost point has no
   even-type preimage -- g_0 has no preimage at all, g_(i+1) only
   g_i -- so BX1 fails at every ghost. The scan is conclusive for
   the infinite system: images of the T-part stay in the T-part by
   construction.

Exact integer arithmetic only; deterministic. Exit 0 iff all checks
pass. Runtime: ~0.1 s (--quick), ~0.4 s (default = full).
"""

import sys

from tools import Checker, evidence_parser

# ------------------------------------------------------- Level-M step

# T_minus attractor cycle values (L33): {1}, {5, 7, 10}, 11-cycle.
TMINUS_CYCLES = frozenset(
    {1} | {5, 7, 10}
    | {17, 25, 37, 55, 82, 41, 61, 91, 136, 68, 34})


def t_b(n, eps):
    """One j = 1 shortcut step with offset eps: n/2 or (3n + eps)/2."""
    return n // 2 if n % 2 == 0 else (3 * n + eps) // 2


def preimage_bucket(step, domain_max):
    """Brute-force preimage lists: image -> sorted preimages, over
    the domain 1..domain_max."""
    bucket = {}
    for y in range(1, domain_max + 1):
        bucket.setdefault(step(y), []).append(y)
    return bucket


# ------------------------------------------------------------- checks

def check_preimage_laws(checker, eps, n_max):
    """BX1 + BX3 for T_b (j = 1, b = eps) against a brute bucket."""
    enabled_residue = (2 * eps) % 3
    bucket = preimage_bucket(lambda n: t_b(n, eps), 3 * n_max)
    ok_even = ok_odd = True
    for x in range(1, n_max + 1):
        pre = bucket.get(x, [])
        evens = [y for y in pre if y % 2 == 0]
        odds = [y for y in pre if y % 2 == 1]
        ok_even &= evens == [2 * x]
        if x % 3 == enabled_residue and (2 * x - eps) // 3 >= 1:
            ok_odd &= odds == [(2 * x - eps) // 3]
        else:
            ok_odd &= odds == []
    checker.check(
        f"1. eps={eps:+d}: unique even-type preimage 2x, x <= {n_max}",
        ok_even)
    checker.check(
        f"1. eps={eps:+d}: odd-type preimage law (iff x = "
        f"{enabled_residue} mod 3; unique; = (2x-eps)/3), x <= {n_max}",
        ok_odd)


def check_label_laws(checker, eps, n_max, k_max=5):
    """BX2 (both directions), Lemma A's level drop, Lemma B."""
    enabled_residue = (2 * eps) % 3
    ok_even = ok_odd = ok_drop = ok_enabled = True
    for k in range(1, k_max + 1):
        mod = 3 ** k
        for x in range(1, n_max + 1):
            ok_even &= (2 * x) % mod == (2 * (x % mod)) % mod
        for y in range(1, n_max + 1, 2):
            ok_odd &= (2 * t_b(y, eps)) % mod == (3 * y + eps) % mod
            ok_enabled &= t_b(y, eps) % 3 == enabled_residue
        if k >= 2:
            for x in range(1, n_max + 1):
                if x % 3 != enabled_residue:
                    continue
                o = (2 * x - eps) // 3
                if o < 1:
                    continue
                rep = (2 * (x % mod) - eps) % mod
                ok_drop &= rep % 3 == 0
                ok_drop &= o % (mod // 3) == (rep // 3) % (mod // 3)
    checker.check(
        f"2. eps={eps:+d}: E-step label doubling mod 3^k, k <= {k_max}",
        ok_even)
    checker.check(
        f"2. eps={eps:+d}: odd forward law 2 lambda(Ty) = "
        f"3 lambda(y) + eps, k <= {k_max}", ok_odd)
    checker.check(
        f"2. eps={eps:+d}: Lemma A level drop (divisibility + "
        f"quotient), 2 <= k <= {k_max}", ok_drop)
    checker.check(
        f"2. eps={eps:+d}: Lemma B odd images enabled", ok_enabled)


def check_gauge(checker, eps, n_max, c=2, k_max=3):
    """Lemma G on data: lambda' = c lambda satisfies the BX(c eps)
    laws -- odd forward with eps' = c eps, enabled class 2 c eps."""
    eps_prime = (c * eps) % 3
    ok_odd = ok_class = True
    for k in range(1, k_max + 1):
        mod = 3 ** k
        for y in range(1, n_max + 1, 2):
            lhs = (2 * c * t_b(y, eps)) % mod
            rhs = (3 * c * y + c * eps) % mod
            ok_odd &= lhs == rhs
    for x in range(1, n_max + 1):
        has_odd = x % 3 == (2 * eps) % 3 and (2 * x - eps) // 3 >= 1
        ok_class &= has_odd == ((c * x) % 3 == (2 * eps_prime) % 3)
    checker.check(
        f"3. eps={eps:+d}, c={c}: relabeled data satisfies the "
        f"BX({eps_prime} mod 3) laws", ok_odd and ok_class)


def check_threshold_b5(checker, n_max):
    """Theorem M+(c) at b = 5: enabled class 1 mod 3, threshold 4."""
    bucket = preimage_bucket(lambda n: t_b(n, 5), 3 * n_max)
    ok = True
    for x in range(1, n_max + 1):
        odds = [y for y in bucket.get(x, []) if y % 2 == 1]
        expect = [(2 * x - 5) // 3] if x % 3 == 1 and x >= 4 else []
        ok &= odds == expect
    checker.check(
        "4. b=5: odd preimage iff x = 1 mod 3 AND x >= (b+3)/2 = 4 "
        "(x = 1 enabled-by-class but below threshold has none)", ok)


def check_lemma_c(checker, n_max):
    """Lemma C at b = 3: enabled set, then the exhausted
    no-labeling contradiction on the witness pair (3, 6)."""
    bucket = preimage_bucket(lambda n: t_b(n, 3), 3 * n_max)
    ok = True
    for x in range(1, n_max + 1):
        odds = [y for y in bucket.get(x, []) if y % 2 == 1]
        expect = [(2 * x - 3) // 3] if x % 3 == 0 and x >= 3 else []
        ok &= odds == expect
    checker.check(
        f"5. b=3: odd-preimage-enabled set = {{3 | x, x >= 3}}, "
        f"x <= {n_max}", ok)
    survivors = [
        (eps, l3, l6)
        for eps in (1, 2)
        for l3 in range(3) for l6 in range(3)
        if l3 == (2 * eps) % 3        # BX3 at enabled x = 3
        and l6 == (2 * eps) % 3       # BX3 at enabled x = 6
        and l6 == (2 * l3) % 3        # BX2 doubling at E(3) = 6
    ]
    checker.check(
        "5. b=3: no (eps, lambda_1(3), lambda_1(6)) satisfies BX3 at "
        "both and BX2 doubling -- exhausted over all 18 assignments",
        survivors == [])


def check_mixing_j2(checker, n_max):
    """Theorem M+(e): j = 2, b(1) = 5, b(3) = 1 -- (WD), (Nd), the
    mixing failure of BX3's existence-iff, and uniqueness."""
    offsets = {1: 5, 3: 1}

    def step(n):
        return n // 2 if n % 2 == 0 else (3 * n + offsets[n % 4]) // 2

    ok_wd = all(step(n) >= 1 for n in range(1, n_max + 1))
    images = [step(r) % 4 for r in (1, 3, 5, 7)]
    ok_nd = len(set(images)) == 4
    bucket = preimage_bucket(step, 3 * n_max)
    odd_pre = {x: [y for y in ys if y % 2 == 1]
               for x, ys in bucket.items()}
    ok_mix = (odd_pre.get(4) == [1] and odd_pre.get(5) == [3]
              and 4 % 3 != 5 % 3)
    ok_unique = all(len(ys) <= 1 for ys in odd_pre.values())
    checker.check("6. j=2 (5,1): (WD) and (Nd) hold", ok_wd and ok_nd)
    checker.check(
        "6. j=2 (5,1): x = 4 and x = 5 in different classes mod 3 "
        "both have odd preimages (existence-iff fails for natural "
        "labels)", ok_mix)
    checker.check(
        f"6. j=2 (5,1): at most one odd-type preimage per point, "
        f"images of y <= {3 * n_max}", ok_unique)


def ancestor_set(root, eps, n_max, terminals, max_steps=10 ** 4):
    """Anc(root) intersected with [1, n_max], decided by forward
    iteration: z is an ancestor iff its orbit hits root before
    entering the terminal set. Returns None if any orbit fails to
    resolve within max_steps (which fails the check)."""
    members = set()
    for z in range(1, n_max + 1):
        n, resolved = z, False
        for _ in range(max_steps):
            if n == root:
                members.add(z)
                resolved = True
                break
            if n in terminals:
                resolved = True
                break
            n = t_b(n, eps)
        if not resolved:
            return None
    return members


def check_difference_system(checker, eps, root, terminals, n_max):
    """Theorem D (arithmetic collapse; C1 = 1, s~ = n + 2) on the
    exactly computed ancestor set of root, levels k in {1, 2}."""
    anc = ancestor_set(root, eps, n_max, terminals)
    checker.check(
        f"7. eps={eps:+d}, root {root}: every z <= {n_max} resolves "
        f"(hits the root or a terminal cycle)", anc is not None)
    if anc is None:
        return

    def f(k, a, x):
        mod = 3 ** k
        return sum(1 for z in anc if z % mod == a and z + 2 <= x)

    grid = range(10, n_max // 2, max(1, n_max // 40))
    ok_d1 = ok_d2 = True
    nonzero = 0
    for k in (1, 2):
        mod = 3 ** k
        for a in range(mod):
            for x in grid:
                fa = f(k, a, x)
                nonzero += fa > 0
                ok_d1 &= f(k, (2 * a) % mod, 2 * x) >= fa
                if a % 3 == (2 * eps) % 3:
                    rep = (2 * a - eps) % mod
                    c = (rep // 3) % (mod // 3)
                    y = (2 * x) // 3 + 2
                    big_f = sum(
                        f(k, b, y) for b in range(mod)
                        if b % (mod // 3) == c)
                    ok_d2 &= big_f >= fa
    checker.check(
        f"7. eps={eps:+d}, root {root}: (D1) even-step inequality on "
        f"the grid, k <= 2", ok_d1)
    checker.check(
        f"7. eps={eps:+d}, root {root}: (D2) odd-step level-drop "
        f"inequality on the grid, k <= 2", ok_d2)
    checker.check(
        f"7. eps={eps:+d}, root {root}: control -- ancestor counts "
        f"non-trivial ({len(anc)} members, {nonzero} nonzero cells)",
        len(anc) > n_max // 20 and nonzero > 0)


def check_ghost_bx1(checker, n_max, ray_len):
    """Proposition S* on a finite truncation: two-sorted domain,
    T-part images stay in the T-part, so the ghost scan is
    conclusive. Every ghost point lacks an even-type preimage."""
    domain = [("n", i) for i in range(1, n_max + 1)]
    domain += [("g", i) for i in range(ray_len)]

    def step(p):
        sort, i = p
        return ("n", t_b(i, 1)) if sort == "n" else ("g", i + 1)

    def parity(p):
        sort, i = p
        return i % 2 if sort == "n" else 1

    pre = {}
    for p in domain:
        pre.setdefault(step(p), []).append(p)
    ok_g0 = pre.get(("g", 0), []) == []
    ok_chain = all(pre.get(("g", i + 1), []) == [("g", i)]
                   for i in range(ray_len - 1))
    ok_no_even = all(
        all(parity(q) == 1 for q in pre.get(("g", i), []))
        for i in range(ray_len))
    checker.check(
        f"8. S* truncation (T-part <= {n_max}, ray length {ray_len}): "
        f"g_0 has no preimage; each g_(i+1) has exactly {{g_i}}; no "
        f"ghost has an even-type preimage (BX1 fails at every ghost)",
        ok_g0 and ok_chain and ok_no_even)


# --------------------------------------------------------------- main

def main():
    arguments = evidence_parser(
        "Verify L96 (backward package BX): preimage laws, label "
        "laws, gauge, threshold, the 3|b refutation, j = 2 mixing, "
        "the difference-inequality system, and the S* BX1 failure."
    ).parse_args()
    quick = arguments.quick
    n_max = 2 * 10 ** 3 if quick else 2 * 10 ** 4
    tree_max = 10 ** 3 if quick else 6 * 10 ** 3

    checker = Checker()
    for eps in (1, -1):
        check_preimage_laws(checker, eps, n_max)
        check_label_laws(checker, eps, n_max)
        check_gauge(checker, eps, n_max)
    check_threshold_b5(checker, n_max)
    check_lemma_c(checker, n_max)
    check_mixing_j2(checker, n_max)
    check_difference_system(checker, 1, 8, {1, 2}, tree_max)
    check_difference_system(checker, -1, 2, TMINUS_CYCLES, tree_max)
    check_ghost_bx1(checker, n_max, 50)
    return checker.finish()


if __name__ == "__main__":
    sys.exit(main())
