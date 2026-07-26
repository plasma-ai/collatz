#!/usr/bin/env python3
"""V7 attack harness for L156 (W-SAT fenced engine witness).

Independent of evidence/main.py (own tree builder, own cycle
detection). Attacks the quantifier regions the evidence skips.

Legs:
  A. Periodic-root completeness sweep: within labels <= 2*10^5, the
     admissible (even, 3-coprime) periodic roots at eps = -1 are
     EXACTLY {10, 34, 68, 82, 136} and at eps = +1 exactly {2}; the
     canonical roots 8/4 are non-periodic; each refuter is
     admissible (even, not divisible by 3).
  B. General-parameter compliance/violation sweep: the statement
     quantifies over ALL C1 >= 1, S0 >= 2C1, and all admissible
     non-periodic roots; the evidence machine-checks only
     (3, 10, 8/4). Sweep (C1, S0) incl. the tight boundary S0 = 2C1
     and non-integer C1, and non-canonical roots, checking every
     engine hypothesis + the exact violation per edge, both gauges.
  C. Independent lap-map recomposition: the affine lap maps at the
     periodic refuters, recomposed edge-by-edge from the surgery
     (not the slope-product shortcut): root 10 lap =
     (8/9)s + (20/9)C1 with fixed point 20 C1; 11-cycle slope
     2048/2187; deep injectivity probe (depth 17) at the canonical
     roots; Ax1-failure inflation spot-check count(N) <= 4N/5 + 1.

Exit 0 iff every leg holds (attack FAILS to kill).
"""

import sys
from fractions import Fraction

fails = []


def check(label, ok):
    print(('  [ok] ' if ok else '  [KILL] ') + label)
    if not ok:
        fails.append(label)


def fwd(u, eps):
    return (3 * u + eps) // 2 if u % 2 else u // 2


def cyc(u, eps):
    seen = set()
    x = u
    while x not in seen:
        seen.add(x)
        x = fwd(x, eps)
    out = [x]
    y = fwd(x, eps)
    while y != x:
        out.append(y)
        y = fwd(y, eps)
    return out


def tree(root, eps, depth, c1, s0):
    """(label, size, kind, parent_label, parent_size) list."""
    out = [(root, s0, 'root', None, None)]
    fr = [(root, s0)]
    for _ in range(depth):
        nxt = []
        for w, s in fr:
            nxt.append((2 * w, 2 * s))
            out.append((2 * w, 2 * s, 'E', w, s))
            if (2 * w - eps) % 3 == 0:
                u = (2 * w - eps) // 3
                if u >= 1 and u % 2 and u != w:
                    so = Fraction(2, 3) * (s + c1)
                    nxt.append((u, so))
                    out.append((u, so, 'O', w, s))
        fr = nxt
    return out


# ---------------------------------------------------------- leg A
def leg_a():
    print('A. periodic-root completeness sweep (labels <= 2*10^5)')
    for eps, expect in ((-1, {10, 34, 68, 82, 136}), (+1, {2})):
        found = set()
        for u in range(2, 200001, 2):
            if u % 3 and u in cyc(u, eps):
                found.add(u)
        check(f'eps={eps:+d}: admissible periodic roots in range are '
              f'exactly {sorted(expect)}', found == expect)
    check('refuters admissible: even and 3-coprime, all five',
          all(r % 2 == 0 and r % 3 for r in (10, 34, 68, 82, 136)))
    check('canonical roots non-periodic: 8 (+1), 4 (-1)',
          8 not in cyc(8, +1) and 4 not in cyc(4, -1))


# ---------------------------------------------------------- leg B
def comply(root, eps, c1, s0, depth=12):
    """Every engine hypothesis + violation, edge-by-edge. Returns
    list of broken hypothesis names (empty = full compliance)."""
    t = tree(root, eps, depth, c1, s0)
    broken = []
    rf = min(Fraction(s0, root), 2 * c1)
    gap = Fraction(2, 3) * c1 + Fraction(eps, 3)
    if not all(fwd(l, eps) == pl for l, s, k, pl, ps in t
               if k != 'root'):
        broken.append('genuine-labels')
    if not all(s == Fraction(2, 3) * (ps + c1)
               for l, s, k, pl, ps in t if k == 'O'):
        broken.append('lemma-S-saturation')
    if not all(s <= 2 * ps for l, s, k, pl, ps in t if k != 'root'):
        broken.append('2-lipschitz')
    if not all(s >= 2 * c1 for l, s, k, pl, ps in t):
        broken.append('size-floor')
    if not all(s + 2 * c1 <= 2 * (ps + 2 * c1)
               for l, s, k, pl, ps in t if k == 'E'):
        broken.append('D1')
    if not all(s + 2 * c1 == Fraction(2, 3) * (ps + 2 * c1)
               + Fraction(4, 3) * c1
               for l, s, k, pl, ps in t if k == 'O'):
        broken.append('D2-saturated')
    if not all(s - Fraction(2, 3) * ps == Fraction(2, 3) * c1
               for l, s, k, pl, ps in t if k == 'O'):
        broken.append('violation-magnitude')
    if not all(s - (Fraction(2, 3) * ps - Fraction(eps, 3)) == gap
               for l, s, k, pl, ps in t if k == 'O'):
        broken.append('genuine-gap')
    if not all(Fraction(s, l) >= rf for l, s, k, pl, ps in t):
        broken.append('ratio-floor')
    if len({l for l, s, k, pl, ps in t}) != len(t):
        broken.append('injectivity')
    return broken


def leg_b():
    print('B. general-parameter + non-canonical-root sweep')
    params = [(Fraction(1), Fraction(2)),          # tight S0 = 2C1
              (Fraction(1), Fraction(5)),
              (Fraction(7), Fraction(14)),         # tight, larger C1
              (Fraction(355, 113), Fraction(1000)),
              (Fraction(10 ** 9 + 7, 10 ** 9), Fraction(3))]
    roots = {+1: [8, 16, 20, 22, 32], -1: [4, 8, 16, 20, 32]}
    for eps in (+1, -1):
        for root in roots[eps]:
            assert root % 2 == 0 and root % 3 and root not in cyc(root, eps)
            bad = []
            for c1, s0 in params:
                b = comply(root, eps, c1, s0)
                if b:
                    bad.append((c1, s0, b))
            check(f'eps={eps:+d} root={root}: full compliance + exact '
                  f'violation at all {len(params)} (C1, S0) pairs',
                  not bad)
            for c1, s0, b in bad:
                print(f'    WITNESS: (C1,S0)=({c1},{s0}) broke {b}')


# ---------------------------------------------------------- leg C
def leg_c():
    print('C. lap recomposition, deep injectivity, Ax1 inflation')
    c1 = Fraction(3)

    def lap(root, eps, cs):
        """Compose the surgery around one backward lap of root's
        cycle: returns (slope, offset) of s -> slope*s + offset."""
        cy = cyc(root, eps)
        assert root in cy
        sl, of = Fraction(1), Fraction(0)
        x = root
        for _ in range(len(cy)):
            # backward step from x: its predecessor IN the cycle is
            # the cycle member mapping forward to x
            pred = [a for a in cy if fwd(a, eps) == x][0]
            if pred % 2 == 0:            # even pred -> E-edge back
                sl, of = 2 * sl, 2 * of
            else:                        # odd pred -> O-edge back
                sl = Fraction(2, 3) * sl
                of = Fraction(2, 3) * (of + cs)
            x = pred
        return sl, of

    sl, of = lap(10, -1, c1)
    check('root-10 lap recomposed = (8/9)s + (20/9)C1, fixed point '
          '20 C1', sl == Fraction(8, 9) and of == Fraction(20, 9) * c1
          and of / (1 - sl) == 20 * c1)
    sl34, _ = lap(34, -1, c1)
    check('root-34 (11-cycle) lap slope recomposed = 2048/2187',
          sl34 == Fraction(2048, 2187))
    for eps, root in ((+1, 8), (-1, 4)):
        t = tree(root, eps, 17, c1, Fraction(10))
        check(f'deep injectivity: labels distinct at depth 17, '
              f'eps={eps:+d} ({len(t)} nodes)',
              len({l for l, s, k, pl, ps in t}) == len(t))
    t = tree(8, +1, 16, c1, Fraction(10))
    ok = True
    for n in (20, 100, 1000, 10 ** 5):
        cnt = sum(1 for l, s, k, pl, ps in t if s <= n)
        if cnt > Fraction(4, 5) * n + 1:
            ok = False
    check('Ax1-failure inflation: count(s <= N) <= 4N/5 + 1 on the '
          'box (ratio floor 5/4 bites)', ok)


if __name__ == '__main__':
    leg_a()
    leg_b()
    leg_c()
    print('ATTACK FAILED TO KILL' if not fails
          else f'KILLS: {len(fails)}')
    sys.exit(1 if fails else 0)
