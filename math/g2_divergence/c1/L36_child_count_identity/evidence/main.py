#!/usr/bin/env python3
"""Evidence for L36 (child count identity).

What this checks
----------------
1. (I) floor formula vs brute enumeration, BOTH signs, on
   adversarial boundary cutoffs (x = v_t - 1, v_t, v_t + 1 around
   every small child, plus sub-v_0 cutoffs) for a sweep of odd
   non-3-multiple u.
2. (II) class-resolved identity q + B(a) vs brute per-class counts
   at h = 1, 2, 3 on the same adversarial cutoffs.
3. Level-up determination: c_0 = v_0 mod 3^h and eps are constant on
   classes u mod 3^{h+1} (exhaustive at h = 1, 2); the uniform
   insufficiency witness u' = u + 2*3^h has
   v_3(v_0(u') - v_0(u)) = h - 1 exactly for h <= 7 (so c_0 is NOT
   a function of u mod 3^h), with the concrete h = 1 pair (5, 11).
4. (III) full windows: constructed cutoffs with r = 0 (T an exact
   multiple of 3^h) give every class exactly q = T/3^h, h <= 3.
5. (IV)(a) closure witnesses: (5, 11, 13) class vectors (1, 1, 0)
   vs (0, 1, 0) at K = 1; (5, 23, 13), (5, 59, 13), (5, 167, 13)
   with totals 2 vs 0 at K = 2, 3, 4 -- each pair congruent
   mod 2*3^K with 3 dividing neither.
6. (IV)(b) scale non-propagation: the witness (101, 119, 805) --
   identical residue data mod 2*3^2, parents' L tie at 4, children's
   L split 5 vs 4 -- plus a deterministic scan producing at least 5
   distinct h = 1 witnesses; and the SAME triple as a cousin witness
   (cousin scales tie 4/4 at the parents, split 4 vs 3 at the
   children).
7. (V) sign mirror: legs 1-2 run verbatim under Cm (3n-1) with
   eps_-, w_t = (2^{eps_-+2t} u + 1)/3, L against 3x - 1 (h = 1, 2).
8. Composition census: summing (I) over the odd tree above root 1
   (t >= 1 child list at u = 1 per L14's self-loop exception;
   3-multiples are leaves whose subtrees are pure rays by L13(c))
   reproduces the BFS enumeration count AND its class split mod 3
   exactly, up to x = 10^4 (quick) / 10^5 (full). This is
   self-consistency over a shared bound-truncated node set, NOT a
   census of Anc(1) on [1, x].

Exact integer arithmetic only. Deterministic.
Runtime: ~0.1 s (--quick, census to 10^4), ~0.2 s (default, census
to 10^5, wider u sweep).
Exit 0 iff all checks pass.
"""

import sys

from tools import Checker, evidence_parser, vp


def eps(u, b):
    """Least admissible exponent: minimal k >= 1 with
    2^k u == b (mod 3); b = 1 for C, b = -1 for the cousin Cm."""
    return 1 if (2 * u - b) % 3 == 0 else 2


def scale(u, x, b):
    """L(u, x) = max{ k >= 0 : 2^k u <= 3x + b }, -1 if none."""
    ceiling = 3 * x + b
    if u > ceiling:
        return -1
    return (ceiling // u).bit_length() - 1


def count_formula(u, x, b):
    """(I): T(u, x) = floor((L - eps)/2) + 1 if L >= eps, else 0."""
    level, e = scale(u, x, b), eps(u, b)
    return (level - e) // 2 + 1 if level >= e else 0


def children_upto(u, x, b):
    """Odd children of u that are <= x, by direct enumeration."""
    out, value = [], (2 ** eps(u, b) * u - b) // 3
    while value <= x:
        out.append(value)
        value = 4 * value + b
    return out


def class_counts_formula(u, x, b, h):
    """(II): the vector (q + B(a))_a over classes a mod 3^h."""
    modulus = 3 ** h
    total = count_formula(u, x, b)
    q, r = divmod(total, modulus)
    counts = [q] * modulus
    c = ((2 ** eps(u, b) * u - b) // 3) % modulus
    for _ in range(r):  # first r classes of the cycle out of c_0
        counts[c] += 1
        c = (4 * c + b) % modulus
    return counts


def class_counts_brute(u, x, b, h):
    modulus = 3 ** h
    counts = [0] * modulus
    for v in children_upto(u, x, b):
        counts[v % modulus] += 1
    return counts


def adversarial_cutoffs(u, b):
    """Boundary cutoffs: around each of the first children, plus
    sub-v_0 values."""
    vs = [(2 ** (eps(u, b) + 2 * t) * u - b) // 3 for t in range(6)]
    cuts = {1, 2, vs[0] - 1, vs[0], vs[0] + 1}
    for v in vs:
        cuts.update((v - 1, v, v + 1))
    return sorted(c for c in cuts if c >= 1)


def check_identity_both_signs(checker, u_max):
    """Legs 1-2 and 7: (I) and (II) vs brute force on adversarial
    cutoffs, for C and for the cousin."""
    for label, b, h_list in (('C (3n+1)', 1, (1, 2, 3)),
                             ('Cm (3n-1) cousin', -1, (1, 2))):
        totals_ok = classes_ok = True
        for u in range(1, u_max, 2):
            if u % 3 == 0:
                continue
            for x in adversarial_cutoffs(u, b):
                totals_ok &= (count_formula(u, x, b)
                              == len(children_upto(u, x, b)))
                for h in h_list:
                    classes_ok &= (class_counts_formula(u, x, b, h)
                                   == class_counts_brute(u, x, b, h))
        checker.check(f'{label}: (I) floor formula = brute count on '
                      f'boundary cutoffs (odd u < {u_max})', totals_ok)
        checker.check(f'{label}: (II) class counts q + B(a) = brute, '
                      f'h in {h_list}', classes_ok)


def check_level_up(checker):
    """Leg 3: one-level-up determination and its sharpness."""
    for h in (1, 2):
        modulus = 3 ** (h + 1)
        buckets = {}
        determined = True
        for u in range(1, 20 * modulus, 2):
            if u % 3 == 0:
                continue
            key = u % modulus
            datum = (eps(u, 1), ((2 ** eps(u, 1) * u - 1) // 3) % 3 ** h)
            determined &= buckets.setdefault(key, datum) == datum
        checker.check(f'(II) level-up: (eps, c_0 mod 3^{h}) constant on '
                      f'classes u mod 3^{h + 1}', determined)
    witness_ok = True
    for h in range(1, 8):
        for u in (5, 7, 11, 25):
            shifted = u + 2 * 3 ** h
            v0 = (2 ** eps(u, 1) * u - 1) // 3
            v0_shifted = (2 ** eps(shifted, 1) * shifted - 1) // 3
            witness_ok &= (eps(shifted, 1) == eps(u, 1)
                           and vp(v0_shifted - v0, 3) == h - 1)
    checker.check('(II) uniform witness: u + 2*3^h shifts v_0 by exact '
                  '3-valuation h - 1 (h <= 7)', witness_ok)
    v0 = lambda u: (2 ** eps(u, 1) * u - 1) // 3
    checker.check('(II) concrete h = 1 pair: v_0(5) = 3 == 0, '
                  'v_0(11) = 7 == 1 (mod 3)',
                  v0(5) == 3 and v0(11) == 7
                  and v0(5) % 3 == 0 and v0(11) % 3 == 1)


def check_full_windows(checker):
    """Leg 4: constructed r = 0 cutoffs give exactly q per class."""
    ok = True
    for u in (1, 5, 7, 11, 25):
        e = eps(u, 1)
        for h in (1, 2, 3):
            for blocks in (1, 2):
                total = blocks * 3 ** h
                level = e + 2 * (total - 1)
                x = (2 ** level * u - 1) // 3  # x = v_{T-1} exactly
                ok &= count_formula(u, x, 1) == total
                ok &= class_counts_formula(u, x, 1, h) == [blocks] * 3 ** h
                ok &= class_counts_brute(u, x, 1, h) == [blocks] * 3 ** h
    checker.check('(III) full windows (r = 0): every class mod 3^h gets '
                  'exactly q = T/3^h (h <= 3)', ok)


def check_no_finite_modulus(checker):
    """Leg 5: the (IV)(a) witnesses at K = 1..4."""
    u, x = 5, 13
    checker.check('(IV)(a) K = 1: (5, 11, 13) class vectors (1, 1, 0) vs '
                  '(0, 1, 0) though 5 == 11 (mod 6)',
                  (5 - 11) % 6 == 0
                  and class_counts_brute(5, x, 1, 1) == [1, 1, 0]
                  and class_counts_brute(11, x, 1, 1) == [0, 1, 0])
    witnesses_ok = True
    for k, partner in ((2, 23), (3, 59), (4, 167)):
        witnesses_ok &= ((u - partner) % (2 * 3 ** k) == 0
                         and partner % 3 != 0
                         and count_formula(u, x, 1) == 2
                         and count_formula(partner, x, 1) == 0)
    checker.check('(IV)(a) K = 2, 3, 4: partners 23, 59, 167 congruent to '
                  '5 mod 2*3^K with totals 2 vs 0', witnesses_ok)


def scale_split_witness(u, partner, x, b):
    """True iff (u, partner, x) is a (IV)(b)-type witness for sign b:
    parents' scales tie, children's scales split."""
    v0 = lambda m: (2 ** eps(m, b) * m - b) // 3
    return (scale(u, x, b) == scale(partner, x, b)
            and scale(v0(u), x, b) != scale(v0(partner), x, b))


def check_scale_non_propagation(checker):
    """Leg 6: the (IV)(b) witness in full, a 5-witness scan, and the
    cousin witness on the same triple."""
    v0 = lambda m: (2 ** eps(m, 1) * m - 1) // 3
    checker.check('(IV)(b) witness (101, 119, 805): residues mod 18 tie, '
                  'v_0 = 67 vs 79 tie mod 3, parent L = 4 = 4, '
                  'child L = 5 vs 4',
                  (101 - 119) % 18 == 0 and v0(101) == 67 and v0(119) == 79
                  and v0(101) % 3 == v0(119) % 3
                  and scale(101, 805, 1) == 4 and scale(119, 805, 1) == 4
                  and scale(67, 805, 1) == 5 and scale(79, 805, 1) == 4)
    found = []
    for u in range(5, 300, 2):
        if u % 3 == 0:
            continue
        partner = u + 18
        if partner % 3 == 0 or eps(u, 1) != eps(partner, 1):
            continue
        if (v0(u) - v0(partner)) % 3 != 0:
            continue
        for x in range(u, 40 * u):
            if scale_split_witness(u, partner, x, 1):
                found.append((u, partner, x))
                break
        if len(found) >= 5:
            break
    checker.check('(IV)(b) scan finds >= 5 distinct h = 1 witnesses '
                  '(mod-18 + v_0-class ties, child scales split)',
                  len(found) >= 5)
    w0 = lambda m: (2 ** eps(m, -1) * m + 1) // 3
    checker.check('(IV)(b) cousin witness on the same triple: w_0 = 135 vs '
                  '159, cousin parent scales tie 4/4, child scales 4 vs 3',
                  w0(101) == 135 and w0(119) == 159
                  and scale(101, 805, -1) == 4 and scale(119, 805, -1) == 4
                  and scale(135, 805, -1) == 4 and scale(159, 805, -1) == 3)


def check_composition_census(checker, bound):
    """Leg 8: sum of (I) over the odd tree above root 1 vs BFS, with
    the u = 1 self-loop exception, node count and class split."""
    nodes = {1}
    frontier = [1]
    while frontier:
        fresh = []
        for u in frontier:
            if u % 3 == 0:
                continue  # 3-multiples: leaves (pure rays, L13(c))
            for child in children_upto(u, bound, 1):
                if child != u and child not in nodes:  # skip 1's self-loop
                    nodes.add(child)
                    fresh.append(child)
        frontier = fresh
    formula_nodes = 1  # the root
    formula_classes = [0, 0, 0]
    formula_classes[1 % 3] += 1  # the root's class
    for u in sorted(nodes):
        if u % 3 == 0:
            continue
        counts = class_counts_formula(u, bound, 1, 1)
        total = sum(counts)
        if u == 1:
            counts = counts[:]
            counts[1] -= 1  # v_0(1) = 1 is the self-loop, not a child
            total -= 1
        formula_nodes += total
        for a in range(3):
            formula_classes[a] += counts[a]
    bfs_classes = [0, 0, 0]
    for u in nodes:
        bfs_classes[u % 3] += 1
    checker.check(f'composition census to x = {bound}: BFS node count '
                  f'({len(nodes)}) = 1 + sum of (I) over the tree',
                  formula_nodes == len(nodes))
    checker.check('composition census: class split mod 3 matches exactly',
                  formula_classes == bfs_classes)


def main():
    arguments = evidence_parser(
        'Verify L36: the floor formula and class-resolved identity vs '
        'brute force both signs, level-up determination, full windows, '
        'the closure-obstruction witnesses, and the composition census.'
    ).parse_args()
    quick = arguments.quick
    checker = Checker()
    check_identity_both_signs(checker, 200 if quick else 1000)
    check_level_up(checker)
    check_full_windows(checker)
    check_no_finite_modulus(checker)
    check_scale_non_propagation(checker)
    check_composition_census(checker, 10 ** 4 if quick else 10 ** 5)
    return checker.finish()


if __name__ == '__main__':
    sys.exit(main())
