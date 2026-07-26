#!/usr/bin/env python3
"""V14 original attack legs for L58 (window-schedule certificates).

Independent flow engine written from Definition G1 as stated on the
filed page (not from the evidence code):

E1: reproduce the k = 2 windowed table row from scratch -- window top
    Bhi = 2^19/3^4, window [Bhi/2, Bhi], D = 18, full binary
    retirement at every window cell, Bellman weight iteration -- both
    signs; require gamma truncation 3668/10000, the exact integer
    certification r^2500 >= Bhi^917, and N-related weight vectors.
E2: soundness on FRESH true-tree data the evidence never touches:
    Lemma C round inequality for the k = 2 windowed certificate on
    tree_{+1}(7) and tree_{+1}(11) (fresh bases), exact rational
    cross-multiplication on an off-lattice X grid, elements to 2e5.
E3: k = 1 emptiness frontier extension: EXHAUSTIVE sweep of all
    nonempty binary retirement subsets of the 20 cells at depth
    cap 5 (2^20 - 1 = 1048575 subsets, both signs) -- the filed
    evidence stops at D = 4 (16383 subsets).  Any subset with
    certificate ratio > 1 refutes Proposition P2.

Exit 0 iff no attack lands.
"""

import sys
from fractions import Fraction
from math import gcd

BHI2 = Fraction(2 ** 19, 3 ** 4)


def avail(a, eps):
    return a % 3 == (2 * eps) % 3


def lifts_of(a, k, eps):
    if not avail(a, eps):
        return []
    m = 3 ** k
    c = (2 * a - eps) % m
    return [(c // 3 + j * 3 ** (k - 1)) % m for j in range(3)]


def beta(e, o):
    return Fraction(2 ** (e + o), 3 ** o)


def cells_leq(D):
    return [(e, d - e) for d in range(1, D + 1) for e in range(d + 1)]


def flow(k, eps, D, retire, c):
    """Definition G1 flow, binary full retirement at `retire`."""
    m = 3 ** k
    L = [lifts_of(a, k, eps) for a in range(m)]
    phi = {(0, 0): c}
    T = [0] * m
    for (e, o) in cells_leq(D):
        cur = []
        for d in range(m):
            v = phi[(e - 1, o)][(2 * d) % m] if e > 0 else 0
            if o > 0 and L[d]:
                v += min(phi[(e, o - 1)][b] for b in L[d])
            cur.append(v)
        if (e, o) in retire:
            for d in range(m):
                T[d] += cur[d]
            phi[(e, o)] = [0] * m
        else:
            phi[(e, o)] = cur
    return T


def bellman(k, eps, D, retire, rounds=30):
    m = 3 ** k
    c = [0 if a % 3 == 0 else 1 for a in range(m)]
    for _ in range(rounds):
        T = flow(k, eps, D, retire, c)
        w = [T[a] if a % 3 else 0 for a in range(m)]
        g = 0
        for v in w:
            g = gcd(g, v)
        if g == 0:
            return c, Fraction(0)
        c = [v // g for v in w]
    T = flow(k, eps, D, retire, c)
    rs = [Fraction(T[a], c[a]) for a in range(m) if c[a]]
    return c, (min(rs) if rs else Fraction(0))


def tree_up_to(base, eps, bound):
    seen, frontier = {base}, [base]
    while frontier:
        nxt = []
        for v in frontier:
            for u in ([2 * v] + ([(2 * v - eps) // 3]
                       if (2 * v - eps) % 3 == 0 and (2 * v - eps) // 3 >= 1
                       else [])):
                if u <= bound and u not in seen:
                    seen.add(u)
                    nxt.append(u)
        frontier = nxt
    return sorted(seen)


def main():
    ok = True
    # Committer quick gate (documented in the provenance index): the
    # verifier's script parses no flags; --quick trims E2's fresh-tree
    # bound 200000 -> 20000 and E3's exhaustive depth cap 5 -> 4.
    quick = '--quick' in sys.argv[1:]

    # ---- E1: reproduce the k=2 windowed row from scratch ----
    D = 18
    win = [(e, o) for (e, o) in cells_leq(D)
           if BHI2 / 2 <= beta(e, o) <= BHI2]
    good = sorted(win) == [(12, 0), (13, 1), (13, 2), (14, 3), (14, 4)]
    ok &= good
    print(f'[{"ok" if good else "ATTACK LANDS"}] window cells = {sorted(win)}')
    cp, rp = bellman(2, +1, D, set(win))
    cm, rm = bellman(2, -1, D, set(win))
    good = (rp == rm and rp > 1
            and rp ** 2500 >= BHI2 ** 917
            and not rp ** 10000 >= BHI2 ** 3669
            and all(cp[a] == cm[(-a) % 9] for a in range(9)))
    ok &= good
    print(f'[{"ok" if good else "ATTACK LANDS"}] independent engine: '
          f'r={rp} both signs, r^2500>=Bhi^917, trunc<3669/10000, '
          f'c vectors N-related')

    # ---- E2: Lemma C on fresh bases ----
    bound = 20_000 if quick else 200_000
    for base in (7, 11):
        elems = tree_up_to(base, +1, bound)
        f = {}
        for a in range(9):
            f[a] = sorted(v for v in elems if v % 9 == a)

        def f_at(a, z):
            from bisect import bisect_right
            arr = f[a % 9]
            if z < 1:
                return 0
            return bisect_right(arr, z.numerator // z.denominator)

        def phi_of(z, c):
            return sum(c[a] * f_at(a, z) for a in range(9))

        viol = 0
        X = Fraction(41, 2)
        while X <= bound:
            lhs = phi_of(X, cp)
            rhs_arg = X / BHI2  # s(D)=0 at eps=+1
            rhs = phi_of(rhs_arg, cp)
            # Phi(X) >= r * Phi(X/Bhi): cross-multiplied exactly
            if lhs * rp.denominator < rp.numerator * rhs:
                viol += 1
            X *= Fraction(3, 2)
        good = viol == 0
        ok &= good
        print(f'[{"ok" if good else "ATTACK LANDS"}] Lemma C on '
              f'tree_+1({base}) to {bound}: violations={viol}')

    # ---- E3: exhaustive k=1 emptiness at D=5, both signs ----
    D5 = 4 if quick else 5
    cells5 = cells_leq(D5)          # 20 cells
    n = len(cells5)
    for eps in (+1, -1):
        L = [lifts_of(a, 1, eps) for a in range(3)]
        best = Fraction(0)
        best_sub = None
        for mask in range(1, 1 << n):
            retire = [cells5[i] for i in range(n) if mask >> i & 1]
            rset = set(retire)
            # inline tiny flow at k=1 with c = unit indicator
            phi = {(0, 0): (0, 1, 1)}
            T = [0, 0, 0]
            for (e, o) in cells5:
                cur = []
                for d in range(3):
                    v = phi[(e - 1, o)][(2 * d) % 3] if e > 0 else 0
                    if o > 0 and L[d]:
                        v += min(phi[(e, o - 1)][b] for b in L[d])
                    cur.append(v)
                if (e, o) in rset:
                    T = [T[i] + cur[i] for i in range(3)]
                    phi[(e, o)] = (0, 0, 0)
                else:
                    phi[(e, o)] = tuple(cur)
            # certificate ratio on support {1,2}
            r = min(Fraction(T[1], 1), Fraction(T[2], 1))
            if r > best:
                best, best_sub = r, retire
        good = best <= 1
        ok &= good
        print(f'[{"ok" if good else "ATTACK LANDS"}] k=1 D={D5} exhaustive '
              f'({(1 << n) - 1} subsets) eps={eps:+d}: best ratio={best}'
              + ('' if good else f' via {best_sub}'))

    print('NO ATTACK LANDED' if ok else 'ATTACK LANDED -- SEE ABOVE')
    return 0 if ok else 1


if __name__ == '__main__':
    sys.exit(main())
