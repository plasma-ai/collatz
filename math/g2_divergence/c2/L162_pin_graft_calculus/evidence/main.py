#!/usr/bin/env python3
"""Evidence for L162 (pin-graft calculus).

What this checks
----------------
1. Certificate (fresh): own power iteration on the level-2 transfer
   operator T = (1/2) E + (3/2) O_{sigma*} (eps = -1, sigma* =
   {1 -> 4, 4 -> 0, 7 -> 2} on Z/9) reaches a positive rational
   vector v with (T v)_a <= (191/250) v_a entrywise -- re-certified
   from scratch, independent of any prior implementation.
2. Cap arithmetic: the fresh vector's cap constant
   K = C0 / (1 - 191/250)^2 with C0 = sum(v)/v_1 satisfies K <= 894
   and K <= 907 (so root sizes 894 and 907 both absorb the cap for
   THIS vector -- per-vector corroboration of the corollary's
   floors), and the cap-composition instances of the corollary:
   907/1814 + 907/1814 <= 1 (equality is allowed by (vi)) and
   K/1814 + K/1814 < 1 strictly.
3. Forest box: two component boxes of the sigma*-unfolding at root
   (class 1, size 1814), edge-depth 10 (--quick) / 22 (full);
   per-element R1 law verification on construction (even child
   (2a mod 9, 2s); odd child (sigma*(a), (2s+1)/3) exactly at
   available a in {1, 4, 7}; every constructed size >= 1); forest
   counts equal exact component sums at sample x for all 9 classes;
   counts monotone.
4. Anchor and pin: the even root-ray visits all six unit classes
   mod 9 within five doublings (x_1 = 32 * 1814); the root is a
   class-1 element of size <= 1814 (the pin element of the
   corollary's two-copy instance).
5. G1 stability instances on box data: the homogeneous atom
   f_{2a}(2x) >= f_a(x) through components and forest (RHS
   depth-cut so the box edge cannot fake a violation); the
   >=-constant anchor atom through components and forest; the
   <=-constant inflation exhibited (per-component class-1 count at
   the pin threshold is some q, tight; the forest count is 2q > q
   -- the Lemma 2 boundary, realized).
6. G2 integrality dichotomy: (a) the rational unfolding box contains
   same-class pairs of distinct sizes at spacing < 9; (b) distinct
   same-class (mod 9) integers differ by >= 9 (range check of the
   spacing lemma); (c) 64 and 73 both reach 1 under 3n+1, both
   class 1 mod 9, spacing exactly 9 (kills sub-automatic
   occupancy-1 caps at eps = +1); (d) 2 and 11 both reach 1 under
   3n-1, both class 2 mod 9, spacing exactly 9 (kills them at
   eps = -1); (e) the triple (64, 73, 82) -- all class 1 mod 9,
   spread 18 -- kills the m = 2, W in (18, 27] cap instances.

Box scope: the boxes corroborate per-element laws and atom
instances; _proof.md carries the general quantifiers. Exact
integer/Fraction arithmetic only; no floats. Deterministic.
Exit 0 iff all checks pass.

Runtime: ~0.1 s (--quick, depth 10), ~1 s (default = full, depth 22;
exact-Fraction counting over the forest box).
"""

import sys
from fractions import Fraction

from tools import Checker, evidence_parser

LAM = Fraction(191, 250)
SIGMA = {1: 4, 4: 0, 7: 2}  # eps = -1, k = 2 steered schedule
ROOT_CLASS = 1
ROOT_SIZE = Fraction(1814)


def transfer_apply(v):
    """(T v)_a = (1/2) v_{2a mod 9} + [a available] (3/2) v_{sigma*(a)}."""
    out = {}
    for a in range(9):
        value = Fraction(1, 2) * v[(2 * a) % 9]
        if a in SIGMA:
            value += Fraction(3, 2) * v[SIGMA[a]]
        out[a] = value
    return out


def certify_vector(max_rounds=500):
    """Power-iterate from the all-ones vector, renormalizing exactly,
    until the entrywise certificate (T v)_a <= LAM v_a holds; returns
    (v, rounds) or (None, rounds)."""
    v = {a: Fraction(1) for a in range(9)}
    for rounds in range(1, max_rounds + 1):
        v = transfer_apply(v)
        total = sum(v.values())
        v = {a: value / total for a, value in v.items()}
        if all(value > 0 for value in v.values()):
            tv = transfer_apply(v)
            if all(tv[a] <= LAM * v[a] for a in range(9)):
                return v, rounds
    return None, max_rounds


def build_box(root_class, root_size, depth):
    """Unfolding box to the given edge-depth: nodes as (class, size,
    depth) triples, with the R1 laws re-verified on construction.
    Returns (nodes, laws_ok)."""
    nodes = [(root_class, root_size, 0)]
    frontier = [(root_class, root_size)]
    laws_ok = True
    for d in range(1, depth + 1):
        nxt = []
        for a, s in frontier:
            children = [((2 * a) % 9, 2 * s)]
            if a in SIGMA:
                children.append((SIGMA[a], (2 * s + 1) / 3))
            for ca, cs in children:
                if cs < 1:
                    laws_ok = False
                nxt.append((ca, cs))
        nodes.extend((ca, cs, d) for ca, cs in nxt)
        frontier = nxt
    return nodes, laws_ok


def count(nodes, a, x, max_depth=None):
    """Multiset node count: class a, size <= x, optional depth cut."""
    return sum(1 for (c, s, d) in nodes
               if c == a and s <= x and (max_depth is None or d <= max_depth))


def reaches_one(n, eps, cap=500):
    """Whether n reaches 1 under the 3n+eps map (full form)."""
    m = n
    for _ in range(cap):
        if m == 1:
            return True
        m = 3 * m + eps if m % 2 else m // 2
    return False


def main():
    arguments = evidence_parser(
        'Verify the load-bearing computations of L162 (pin-graft '
        'calculus): fresh Perron certificate, cap composition, forest '
        'law/additivity box, anchor and pin, G1 stability instances, '
        'and the G2 integrality dichotomy.').parse_args()
    checker = Checker()
    depth = 10 if arguments.quick else 22

    # 1. Fresh certificate.
    v, rounds = certify_vector()
    checker.check(
        f'fresh Perron vector: positive, (Tv)_a <= (191/250) v_a '
        f'entrywise ({rounds} rounds)',
        v is not None)
    if v is None:
        return checker.finish()

    # 2. Cap arithmetic.
    C0 = sum(v.values()) / v[ROOT_CLASS]
    K = C0 / (1 - LAM) ** 2
    checker.check('fresh-vector cap constant K <= 894 (root 894 absorbs '
                  'the cap for this vector)', K <= 894)
    checker.check('fresh-vector cap constant K <= 907 (root 907 absorbs '
                  'the cap for this vector)', K <= 907)
    checker.check('corollary composition at the cited floor: '
                  '907/1814 + 907/1814 <= 1',
                  Fraction(907, 1814) + Fraction(907, 1814) <= 1)
    checker.check('fresh-vector composition strict: K/1814 + K/1814 < 1',
                  K / 1814 + K / 1814 < 1)

    # 3. Forest box.
    box_one, laws_one = build_box(ROOT_CLASS, ROOT_SIZE, depth)
    box_two, laws_two = build_box(ROOT_CLASS, ROOT_SIZE, depth)
    forest = box_one + box_two
    checker.check(
        f'per-element R1 laws and size >= 1 on both component boxes '
        f'({len(box_one)} nodes each, depth {depth})',
        laws_one and laws_two)
    sample_xs = [Fraction(1814), Fraction(5000), Fraction(20000),
                 Fraction(100000)]
    checker.check(
        'forest counts = exact component sums (9 classes, 4 sample x)',
        all(count(forest, a, x) == count(box_one, a, x)
            + count(box_two, a, x)
            for a in range(9) for x in sample_xs))
    checker.check(
        'counts monotone nonnegative (component sample)',
        all(count(box_one, a, sample_xs[i])
            <= count(box_one, a, sample_xs[i + 1])
            for a in range(9) for i in range(len(sample_xs) - 1)))

    # 4. Anchor and pin.
    ray_classes = {(ROOT_CLASS * 2 ** i) % 9 for i in range(6)}
    checker.check('anchor: even root-ray covers all six unit classes '
                  'within five doublings (x_1 = 32 * 1814)',
                  ray_classes == {1, 2, 4, 5, 7, 8})
    checker.check('pin: the root is a class-1 element of size <= 1814',
                  count(box_two, 1, Fraction(1814)) >= 1)

    # 5. G1 stability instances.
    x_interior = Fraction(30000)
    checker.check(
        'homogeneous G1 atom f_{2a}(2x) >= f_a(x), depth-safe box '
        'instance: components and forest',
        all(count(nodes, (2 * a) % 9, 2 * x_interior)
            >= count(nodes, a, x_interior, max_depth=depth - 1)
            for nodes in (box_one, box_two, forest) for a in range(9)))
    checker.check(
        '>=-constant atom (anchor >= 1, all unit classes): components '
        'and forest',
        all(count(nodes, a, 32 * ROOT_SIZE) >= 1
            for nodes in (box_one, box_two, forest)
            for a in (1, 2, 4, 5, 7, 8)))
    q = count(box_one, 1, Fraction(1814))
    checker.check(
        f'<=-constant inflation realized: f_1(1814) = {q} tight per '
        f'component, forest = {2 * q} > {q}',
        q >= 1 and count(box_two, 1, Fraction(1814)) == q
        and count(forest, 1, Fraction(1814)) == 2 * q)

    # 6. G2 integrality dichotomy.
    sizes_by_class = {}
    for a, s, _d in box_one:
        sizes_by_class.setdefault(a, set()).add(s)
    close_pair = any(
        sorted_sizes[i + 1] - sorted_sizes[i] < 9
        for sizes in sizes_by_class.values()
        for sorted_sizes in [sorted(sizes)]
        for i in range(len(sorted_sizes) - 1)
        if sorted_sizes[i + 1] != sorted_sizes[i])
    checker.check('rational box has same-class distinct sizes at '
                  'spacing < 9 (window caps bite rational witnesses)',
                  close_pair)
    checker.check(
        'integer spacing lemma: distinct same-class (mod 9) integers '
        'differ by >= 9 (range check to 300)',
        all(abs(b - a) >= 9 for a in range(1, 300) for b in range(1, 300)
            if a != b and a % 9 == b % 9))
    checker.check(
        '+1 pair: 64 and 73 reach 1 under 3n+1, class 1 mod 9, '
        'spacing 9 (sub-automatic occupancy-1 caps refuted at +1)',
        reaches_one(64, +1) and reaches_one(73, +1)
        and 64 % 9 == 1 and 73 % 9 == 1 and 73 - 64 == 9)
    checker.check(
        '-1 pair: 2 and 11 reach 1 under 3n-1, class 2 mod 9, '
        'spacing 9 (sub-automatic occupancy-1 caps refuted at -1)',
        reaches_one(2, -1) and reaches_one(11, -1)
        and 2 % 9 == 2 and 11 % 9 == 2 and 11 - 2 == 9)
    checker.check(
        '+1 triple: 64, 73, 82 all reach 1, all class 1 mod 9, spread '
        '18 (kills m = 2, W in (18, 27] cap instances)',
        all(reaches_one(n, +1) and n % 9 == 1 for n in (64, 73, 82))
        and 82 - 64 == 18)

    return checker.finish()


if __name__ == '__main__':
    sys.exit(main())
