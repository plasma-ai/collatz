#!/usr/bin/env python3
"""V14 original attack legs for L57 (quantified anchor barrier).

A1: mass audit of the Theorem 2 counter-model core on [1, N]:
    independent censuses of tree_{-1}(b) for b in {1, 5, 17, 8, 26},
    pairwise disjointness where the proof asserts it, and the
    completeness-failure inequality count(tree(8)) <= x - count(tree(5))
    - count(tree(17)) on a grid (the certified trees live in the
    complement of the witness tree).  Also records empirical growth
    ratios count/x^(1093/2500) for the certified trees.
A2: dilation-rigidity ingredients (Lemma 8) on FRESH bases never in
    the filed evidence or the earlier verification: for b == -1 mod 3^k, unit,
    compute the true minimal class-1 element m_1 of tree_{+1}(b) by
    honest membership sweep, then check floor, availability residue,
    odd companion in-tree strictly below.
A3: minimal element of tree_{-1}(1) congruent to 26 mod 27 (the page
    says 512, on the doubling ray of 1); sweep all candidates < 512.

Exit 0 iff no attack lands.
"""

import sys

N = 50_000


def t(n, eps):
    return n // 2 if n % 2 == 0 else (3 * n + eps) // 2


def reaches(n, b, eps):
    seen = set()
    while n not in seen:
        if n == b:
            return True
        seen.add(n)
        n = t(n, eps)
    return False


def tree_census(b, eps, limit):
    return {n for n in range(1, limit + 1) if reaches(n, b, eps)}


def main():
    ok = True

    # ---- A1: mass audit ----
    trees = {b: tree_census(b, -1, N) for b in (1, 5, 17, 8, 26)}
    for a, b in ((1, 5), (1, 17), (5, 17), (8, 5), (8, 17),
                 (26, 1), (26, 17)):
        inter = trees[a] & trees[b]
        good = not inter
        ok &= good
        print(f'[{"ok" if good else "ATTACK LANDS"}] tree(-1,{a}) disjoint '
              f'tree(-1,{b}) on [1,{N}]'
              + ('' if good else f' -- overlap {sorted(inter)[:5]}'))
    # 8 reaches 1 and 26 reaches 5: containments the proof implies
    good = trees[8] <= trees[1] and trees[26] <= trees[5]
    ok &= good
    print(f'[{"ok" if good else "ATTACK LANDS"}] tree(8) in tree(1), '
          f'tree(26) in tree(5)')
    for x in (1_000, 5_000, 20_000, N):
        c8 = sum(1 for n in trees[8] if n <= x)
        c5 = sum(1 for n in trees[5] if n <= x)
        c17 = sum(1 for n in trees[17] if n <= x)
        good = c8 <= x - c5 - c17
        ok &= good
        gam = x ** (1093 / 2500)
        print(f'[{"ok" if good else "ATTACK LANDS"}] x={x}: count8={c8} '
              f'<= x - count5 - count17 = {x - c5 - c17}; '
              f'growth ratios c5/x^g={c5 / gam:.2f} c17/x^g={c17 / gam:.2f}')

    # ---- A2: fresh-base dilation ingredients ----
    fresh = [(2, 44), (2, 62), (2, 71), (3, 107), (3, 134),
             (4, 323), (4, 404), (5, 485)]
    for k, b in fresh:
        assert b % 3 ** k == 3 ** k - 1 and b % 3 != 0, (k, b)
        members = [w for w in range(1, b + 1)
                   if w % 3 ** k == 3 ** k - 1 and reaches(w, b, +1)]
        m1 = min(members)
        u = (2 * m1 - 1) // 3
        good = (m1 >= 3 ** k - 1 and m1 % 3 == 2
                and (2 * m1 - 1) % 3 == 0 and u % 2 == 1
                and 1 <= u < m1 and t(u, +1) == m1 and reaches(u, b, +1))
        ok &= good
        print(f'[{"ok" if good else "ATTACK LANDS"}] k={k} b={b}: '
              f'm_1={m1} u={u} floor/residue/companion all hold')

    # ---- A3: true class-1 minimum of the base-1 pullback at k=3 ----
    # The page's load-bearing claim: the base-1 pullback FAILS the sharp
    # anchor (vii''_{3,26}), i.e. its minimal element == 26 mod 27 exceeds
    # 26.  (512 = 2^9 is the ray-entailed witness, not the model minimum;
    # the honest minimum, computed here, is 53.)
    members = [m for m in range(26, 513, 27) if reaches(m, 1, -1)]
    good = bool(members) and min(members) == 53 and min(members) > 26
    ok &= good
    print(f'[{"ok" if good else "ATTACK LANDS"}] minimal == 26 mod 27 '
          f'element of tree(-1,1) is {min(members) if members else None} '
          f'(> 26: sharp-instance failure confirmed; 512 is ray witness)')
    good = reaches(512, 1, -1) and 512 % 27 == 26
    ok &= good
    print(f'[{"ok" if good else "ATTACK LANDS"}] 512 in tree(-1,1), '
          f'== 26 mod 27')

    print('NO ATTACK LANDED' if ok else 'ATTACK LANDED -- SEE ABOVE')
    return 0 if ok else 1


if __name__ == '__main__':
    sys.exit(main())
