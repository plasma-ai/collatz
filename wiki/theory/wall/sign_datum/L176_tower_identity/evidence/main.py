#!/usr/bin/env python3
"""Evidence for L176 (tower identity).

What this checks
----------------
1. Tower identity: 3^r v_r = 2^E N - c R(w) at EVERY node of the
   backward trees over a grid of roots, both signs, to the sweep
   depth and letter fence (full mode extends depth and fence past
   the quick box).
2. rho identification: the closed-sum R(w) equals the generation
   recursion rho -> 2^s rho + 3^r at every swept node, both signs.
3. Pullback equivalence: at every node of a witness tree and every
   (i0, b0) on a grid, the depth-r scale cut 2^i0 v_r <= 3^b0 N
   holds iff 2^(i0+E) N <= 3^(b0+r) N + c 2^i0 R(w).
4. The N = 121 exhibit: words (2,1)/(8,1) realize chains
   (161, 107)/(10325, 6883), R = 5 = 5, cut ladders (b <= 4) differ
   with firing entries on both sides.
5. The witness ledger: N = 13 same-words witness (chains
   (17, 11)/(1109, 739), R = 5, ratio 67, both-nonvacuous); N = 11
   least witness (words (1,2)/(7,2), chains (7, 9)/(469, 625),
   R = 7, both-nonvacuous); and the minimality sweep -- N = 11 is
   the LEAST odd root carrying a both-nonvacuous depth-2 pair under
   the fences (c = +1, depth exactly 2, s <= 8, b <= 4), checked
   over all odd N < 200.
6. Generation-1 degeneracy: R = 1 on every one-letter word (checked
   symbolically over the letter range), and the channel takes
   MULTIPLE values across depth-2 words of the N = 121 tree (the
   depth-2 refutation is not a degeneracy artifact).
7. Mirror witnesses (c = -1): depth-1 N = 5 words (2)/(4) -> 7/27
   with R = 1 = 1 and differing firing ladders; units-only depth-2
   variant (2,3)/(8,3) -> chains (7, 19)/(427, 1139), all units,
   R = 11 = 11, ladders differ.

Exact integer arithmetic only; no floats. Deterministic.
Exit 0 iff all checks pass.

Runtime: ~0.1 s (--quick), ~0.5 s (default = full).
"""

import sys

from tools import Checker, evidence_parser


# ----------------------------------------------------------- the tree

def children(v, c, smax):
    """Fenced generation step: odd positive (2^s v - c)/3, s >= 1."""
    out = []
    for s in range(1, smax + 1):
        num = (2 ** s) * v - c
        if num % 3 == 0:
            u = num // 3
            if u > 0 and u % 2 == 1:
                out.append((s, u))
    return out


def build_tree(N, c, depth, smax):
    """Levels of (value, word) pairs from root N."""
    levels = [[(N, ())]]
    for _ in range(depth):
        nxt = []
        for v, w in levels[-1]:
            for s, u in children(v, c, smax):
                nxt.append((u, w + (s,)))
        levels.append(nxt)
    return levels


def R_closed(word):
    """Closed sum: R(w) = sum 3^(i-1) 2^(s_{i+1}+...+s_r)."""
    r = len(word)
    return sum(3 ** (i - 1) * 2 ** sum(word[i:]) for i in range(1, r + 1))


def R_recursive(word):
    """Generation recursion: rho -> 2^s rho + 3^r, rho = 0 at root."""
    rho = 0
    for r, s in enumerate(word):
        rho = 2 ** s * rho + 3 ** r
    return rho


def path_values(N, c, word):
    vals, v = [], N
    for s in word:
        v = ((2 ** s) * v - c) // 3
        vals.append(v)
    return vals


def scale_bits(v, N, bmax):
    """Cut ladder: max{i : 2^i v <= 3^b N} per b (-1 = vacuous)."""
    out = []
    for b in range(bmax + 1):
        t = 3 ** b * N
        i = -1
        while (2 ** (i + 1)) * v <= t:
            i += 1
        out.append(i)
    return tuple(out)


# --------------------------------------------------------------- legs

def check_identity(checker, roots, depth, smax):
    """Legs 1-2: the tower identity and the rho identification at
    every node, both signs."""
    for c in (1, -1):
        ident = rho_id = True
        nodes = 0
        for N in roots:
            levels = build_tree(N, c, depth, smax)
            for r, level in enumerate(levels):
                for v, w in level:
                    nodes += 1
                    if 3 ** r * v != 2 ** sum(w) * N - c * R_closed(w):
                        ident = False
                    if R_closed(w) != R_recursive(w):
                        rho_id = False
        checker.check(f'tower identity 3^r v = 2^E N - c R(w) at every '
                      f'node (c = {c:+d}, {len(roots)} roots, depth '
                      f'<= {depth}, s <= {smax}, {nodes} nodes)', ident)
        checker.check(f'rho identification: closed sum = generation '
                      f'recursion at every swept word (c = {c:+d})',
                      rho_id)


def check_pullback(checker, N, c, depth, smax, imax, bmax):
    """Leg 3: pullback equivalence on a cut grid at every node."""
    ok = True
    tested = 0
    levels = build_tree(N, c, depth, smax)
    for r, level in enumerate(levels):
        if r == 0:
            continue
        for v, w in level:
            E, R = sum(w), R_closed(w)
            for i0 in range(imax + 1):
                for b0 in range(bmax + 1):
                    tested += 1
                    node_cut = (2 ** i0) * v <= (3 ** b0) * N
                    root_cut = (2 ** (i0 + E)) * N <= \
                        (3 ** (b0 + r)) * N + c * (2 ** i0) * R
                    if node_cut != root_cut:
                        ok = False
    checker.check(f'pullback equivalence: node cut == root-normalized '
                  f'cut with tower c 2^i0 R(w), N = {N}, c = {c:+d}, '
                  f'every node to depth {depth}, grid i0 <= {imax}, '
                  f'b0 <= {bmax} ({tested} instances)', ok)


def check_exhibit(checker):
    """Leg 4: the N = 121 exhibit."""
    N, c = 121, 1
    p1 = path_values(N, c, (2, 1))
    p2 = path_values(N, c, (8, 1))
    checker.check('exhibit realizes: N = 121, c = +1, (2,1) -> '
                  '(161, 107) and (8,1) -> (10325, 6883)',
                  p1 == [161, 107] and p2 == [10325, 6883])
    checker.check('exhibit channel EQUAL: R((2,1)) = R((8,1)) = 5',
                  R_closed((2, 1)) == 5 and R_closed((8, 1)) == 5)
    t1 = scale_bits(107, N, 4)
    t2 = scale_bits(6883, N, 4)
    checker.check(f'exhibit ladders differ at firing cuts: {t1} vs '
                  f'{t2}, both nonvacuous',
                  t1 != t2 and max(t1) >= 0 and max(t2) >= 0)


def both_nonvacuous_pairs(N, c, smax, bmax):
    """Depth-exactly-2 equal-R pairs with differing ladders, both
    nonvacuous; returns list of (w1, w2)."""
    words = []
    for s1, u1 in children(N, c, smax):
        for s2, u2 in children(u1, c, smax):
            words.append(((s1, s2), u2))
    res = []
    for i in range(len(words)):
        for j in range(i + 1, len(words)):
            (w1, v1), (w2, v2) = words[i], words[j]
            if R_closed(w1) == R_closed(w2) and v1 != v2:
                t1 = scale_bits(v1, N, bmax)
                t2 = scale_bits(v2, N, bmax)
                if t1 != t2 and max(t1) >= 0 and max(t2) >= 0:
                    res.append((w1, w2))
    return res


def check_ledger(checker, nsweep):
    """Leg 5: the witness ledger and the least-witness sweep."""
    p1 = path_values(13, 1, (2, 1))
    p2 = path_values(13, 1, (8, 1))
    t1, t2 = scale_bits(11, 13, 4), scale_bits(739, 13, 4)
    checker.check('N = 13 witness: (2,1) -> (17, 11), (8,1) -> '
                  '(1109, 739), R = 5 = 5, value gap beyond factor '
                  '64, both ladders firing',
                  p1 == [17, 11] and p2 == [1109, 739]
                  and R_closed((2, 1)) == R_closed((8, 1)) == 5
                  and 739 > 64 * 11 and 739 // 11 == 67
                  and t1 != t2 and max(t1) >= 0 and max(t2) >= 0)
    q1 = path_values(11, 1, (1, 2))
    q2 = path_values(11, 1, (7, 2))
    u1, u2 = scale_bits(9, 11, 4), scale_bits(625, 11, 4)
    checker.check('N = 11 witness: (1,2) -> (7, 9), (7,2) -> '
                  '(469, 625), R = 7 = 7, both ladders firing',
                  q1 == [7, 9] and q2 == [469, 625]
                  and R_closed((1, 2)) == R_closed((7, 2)) == 7
                  and u1 != u2 and max(u1) >= 0 and max(u2) >= 0)
    least = None
    for N in range(3, nsweep, 2):
        if both_nonvacuous_pairs(N, 1, smax=8, bmax=4):
            least = N
            break
    checker.check(f'least-witness sweep: N = 11 is the least odd root '
                  f'with a both-nonvacuous depth-2 equal-R separated '
                  f'pair (c = +1, s <= 8, b <= 4; swept odd N < '
                  f'{nsweep})', least == 11)


def check_degeneracy(checker, smax):
    """Leg 6: generation-1 degeneracy and depth-2 nondegeneracy."""
    checker.check(f'generation-1 degeneracy: R = 1 on every one-letter '
                  f'word, s <= {smax}',
                  all(R_closed((s,)) == 1 for s in range(1, smax + 1)))
    levels = build_tree(121, 1, 2, 8)
    values = {R_closed(w) for _, w in levels[2]}
    checker.check('depth-2 channel nondegenerate on the N = 121 tree: '
                  'R takes multiple values across depth-2 words',
                  len(values) > 1)


def check_mirror(checker):
    """Leg 7: the c = -1 mirror witnesses."""
    u1 = path_values(5, -1, (2,))
    u2 = path_values(5, -1, (4,))
    s1, s2 = scale_bits(7, 5, 3), scale_bits(27, 5, 3)
    checker.check('mirror depth-1 witness: N = 5, c = -1, (2) -> 7 and '
                  '(4) -> 27, R = 1 = 1, ladders differ at firing cuts',
                  u1 == [7] and u2 == [27]
                  and R_closed((2,)) == R_closed((4,)) == 1
                  and s1 != s2 and max(s1) >= 0)
    m1 = path_values(5, -1, (2, 3))
    m2 = path_values(5, -1, (8, 3))
    r1, r2 = scale_bits(19, 5, 4), scale_bits(1139, 5, 4)
    checker.check('mirror units-only depth-2 variant: (2,3) -> (7, 19) '
                  'and (8,3) -> (427, 1139), all units, R = 11 = 11, '
                  'ladders differ with a firing entry',
                  m1 == [7, 19] and m2 == [427, 1139]
                  and all(x % 3 != 0 for x in m1 + m2)
                  and R_closed((2, 3)) == R_closed((8, 3)) == 11
                  and r1 != r2 and max(r1) >= 0)


# --------------------------------------------------------------- main

def main():
    arguments = evidence_parser(
        'Verify L176 (tower identity): the identity and rho '
        'identification at every swept node, the pullback '
        'equivalence, the refutation witnesses with the '
        'least-witness sweep, and the mirror legs.').parse_args()
    quick = arguments.quick
    checker = Checker()
    roots = (5, 7, 11, 13, 25, 37, 55, 97, 121, 125)
    check_identity(checker, roots,
                   depth=4 if quick else 6,
                   smax=8 if quick else 12)
    check_pullback(checker, N=121, c=1,
                   depth=3 if quick else 4,
                   smax=8, imax=4, bmax=4 if quick else 6)
    check_exhibit(checker)
    check_ledger(checker, nsweep=200 if quick else 1000)
    check_degeneracy(checker, smax=8 if quick else 12)
    check_mirror(checker)
    return checker.finish()


if __name__ == '__main__':
    sys.exit(main())
