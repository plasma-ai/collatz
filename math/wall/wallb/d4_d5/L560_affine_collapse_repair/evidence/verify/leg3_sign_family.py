#!/usr/bin/env python3
"""Leg 3 -- statement (iv): twin transport, anchors, and THE REFUTATION LEG.

Part A (reproduction, pointwise on symmetric windows): negation carries
v_2(x + 1)-layers onto v_2(x - 1)-layers and the compound family onto
its mirror as exact set images on [-W, W]; twin parameter class equals
both the negated primary class and the closed form inv(3)(2^(t+1) + 1);
counts on positive windows agree (moduli and densities unchanged).

Part B (reproduction): for each of the six (q, c) the length-s parity
word is a bijection on Z/2^s, and the all-ones class is exactly
x == -c inv(q - 2) mod 2^s (exhaustive, s <= 10) -- Lemma 8's TRUE parts.

Part C (THE REFUTATION): the displayed clause "the word<->class
bijection is identical" (proof: "literally the same map for all six
(q, c)") is FALSE. This leg PASSES by exhibiting, for every one of the
15 pairs of distinct (q, c), a residue x mod 2^s (s <= 4) whose parity
words differ -- and by exhibiting the internal contradiction: the
all-ones anchors of (3, +1) and (3, -1) already differ mod 4 (3 vs 1),
so the word -> class maps cannot coincide.

WOULD-FAIL INPUTS: if the six word maps were literally the same map (the
claim as displayed), Part C's witness search would come up empty on some
pair and the leg would FAIL; a wrong anchor formula fails Part B at
(q, c, s) = (5, 1, 3); a broken mirror class fails Part A at t = 4.

Exact integer arithmetic; no floats, no sampling.
Rerun: python3 leg3_sign_family.py   (exit 0 iff the leg passes)
"""

import sys
from itertools import combinations

GRID_QC = tuple((q, c) for q in (3, 5, 9) for c in (-1, 1))


def v2(n: int) -> int:
    n = abs(n)
    return (n & -n).bit_length() - 1


def parity_word(x: int, k: int, q: int, c: int) -> tuple[int, ...]:
    out = []
    for _ in range(k):
        odd = x & 1
        out.append(odd)
        x = (q * x + c) // 2 if odd else x // 2
    return tuple(out)


def main() -> int:
    # Part A: twin transport as exact set images on symmetric windows
    for t in (2, 3, 4, 5, 6):
        w = 1 << (t + 5)
        primary = {x for x in range(-w, w + 1)
                   if x % 2 == 0 and 3 * (x // 2) + 1 != 0
                   and v2(3 * (x // 2) + 1) == t + 1}
        mirror = {x for x in range(-w, w + 1)
                  if x % 2 == 0 and 3 * (x // 2) - 1 != 0
                  and v2(3 * (x // 2) - 1) == t + 1}
        if {-x for x in primary} != mirror:
            print(f'FAIL: negation does not carry compound onto mirror, t={t}')
            return 1
        pmod = 1 << (t + 2)
        prim_z = {z % pmod for z in range(pmod << 2) if v2(3 * z + 1) == t + 1}
        twin_z = {z % pmod for z in range(pmod << 2) if v2(3 * z - 1) == t + 1}
        closed = {pow(3, -1, pmod) * ((1 << (t + 1)) + 1) % pmod}
        if twin_z != {(-z) % pmod for z in prim_z} or twin_z != closed:
            print(f'FAIL: twin parameter class at t={t}')
            return 1
        pos_p = sum(1 for x in range(0, w) if x % 2 == 0
                    and v2(3 * (x // 2) + 1) == t + 1)
        pos_m = sum(1 for x in range(0, w) if x % 2 == 0 and x
                    and v2(3 * (x // 2) - 1) == t + 1)
        if pos_p != pos_m:
            print(f'FAIL: positive-window counts differ, t={t}')
            return 1
        neg_climb = {-x for x in range(-w, w + 1) if x != -1 and v2(x + 1) == t}
        twin_climb = {x for x in range(-w, w + 1) if x != 1 and v2(x - 1) == t}
        if neg_climb != twin_climb:
            print(f'FAIL: climb layer negation at t={t}')
            return 1
    # Part B: per-(q, c) bijectivity and exact all-ones anchors
    for s in range(1, 11):
        mod = 1 << s
        for q, c in GRID_QC:
            words = {parity_word(x, s, q, c) for x in range(mod)}
            if len(words) != mod:
                print(f'FAIL: word map not bijective at (q,c,s)=({q},{c},{s})')
                return 1
            ones = tuple([1] * s)
            hits = [x for x in range(mod) if parity_word(x, s, q, c) == ones]
            if hits != [(-c * pow(q - 2, -1, mod)) % mod]:
                print(f'FAIL: anchor at (q,c,s)=({q},{c},{s})')
                return 1
    # Part C: the refutation -- the six word maps are pairwise distinct
    for (q1, c1), (q2, c2) in combinations(GRID_QC, 2):
        witness = None
        for s in (2, 3, 4):
            for x in range(1 << s):
                if parity_word(x, s, q1, c1) != parity_word(x, s, q2, c2):
                    witness = (s, x)
                    break
            if witness:
                break
        if witness is None:
            print(f'FAIL: no witness -- ({q1},{c1}) and ({q2},{c2}) share '
                  f'the same word map through s = 4 (claim would stand)')
            return 1
    a_plus = (-1 * pow(1, -1, 4)) % 4     # (3, +1) anchor mod 4
    a_minus = (+1 * pow(1, -1, 4)) % 4    # (3, -1) anchor mod 4
    if a_plus == a_minus:
        print('FAIL: (3, +1) and (3, -1) anchors coincide mod 4')
        return 1
    print('leg3 PASS: twin transport exact on symmetric windows; per-(q, c) '
          'bijectivity and anchors exact through s = 10; REFUTATION BACKED: '
          'all 15 pairs of (q, c) have differing word maps (s <= 4), and the '
          '(3, +1)/(3, -1) anchors differ mod 4 -- "literally the same map" '
          'is false as displayed')
    return 0


if __name__ == '__main__':
    sys.exit(main())
