#!/usr/bin/env python3
"""V3 independent attack harness for L36 (child count identity).

Independent of the claim's evidence code: everything below is
re-implemented from the STATEMENT alone, with dist_h computed via a
cycle-position table (discrete log along the sigma cycle) instead of
the r-step walk the filed evidence uses.

Attack legs:
A. r-edge engineered cutoffs: for each (u, h, sign), build cutoffs x
   that force r in {0, 1, 3^h - 1} exactly (x = v_{T-1} and x = v_{T-1} +- 1),
   h <= 6, u sweep including 10^18- and 10^50-scale values, both signs.
   Verify (I) totals and (II) class vectors against brute enumeration.
B. Independent (II) recomputation via position table for deterministic
   pseudo-random u up to 10^12, h <= 5, both signs, adversarial cutoffs.
C. Degenerate/boundary probes: u = 1 self-loop family, T = 0 region
   (x < v_0: every class must get 0), T = 1 (L = eps), cousin at h = 3
   (filed evidence stops at cousin h <= 2).
D. (IV)(a) mechanism beyond the filed K <= 4: partners u' = 5 + 2*3^K
   for K = 5..8 must give T' = 0 vs T = 2 at x = 13 with full residue
   agreement mod 2*3^K.
Exit 0 iff no discrepancy (i.e., the attack FAILS to kill).
"""

import sys

FAILS = []


def check(label, ok):
    if not ok:
        FAILS.append(label)
        print(f'  [KILL] {label}')


def eps(u, b):
    # least k >= 1 with 2^k u == b (mod 3)
    return 1 if (2 * u - b) % 3 == 0 else 2


def v(u, t, b):
    return (2 ** (eps(u, b) + 2 * t) * u - b) // 3


def scale_slow(u, x, b):
    # max k >= 0 with 2^k u <= 3x + b, by explicit doubling (no bit_length)
    ceiling = 3 * x + b
    if u > ceiling:
        return -1
    k, p = 0, 2 * u
    while p <= ceiling:
        k += 1
        p *= 2
    return k


def count_formula(u, x, b):
    level, e = scale_slow(u, x, b), eps(u, b)
    return (level - e) // 2 + 1 if level >= e else 0


def brute_children(u, x, b):
    out, t = [], 0
    while True:
        val = v(u, t, b)
        if val > x:
            return out
        out.append(val)
        t += 1


def position_table(h, b):
    # positions along the single sigma-cycle mod 3^h starting at 1
    modulus = 3 ** h
    pos, c = {}, 1 % modulus
    for i in range(modulus):
        assert c not in pos, 'cycle shorter than 3^h -- L14 violated'
        pos[c] = i
        c = (4 * c + b) % modulus
    assert c == 1 % modulus, 'not a cycle -- L14 violated'
    return pos


def class_vector_independent(u, x, b, h, pos):
    # (II) via discrete-log positions: B(a) = [ (pos(a)-pos(c0)) mod 3^h < r ]
    modulus = 3 ** h
    total = count_formula(u, x, b)
    q, r = divmod(total, modulus)
    c0 = v(u, 0, b) % modulus
    return [q + (1 if (pos[a] - pos[c0]) % modulus < r else 0)
            for a in range(modulus)]


def brute_vector(u, x, b, h):
    modulus = 3 ** h
    counts = [0] * modulus
    for w in brute_children(u, x, b):
        counts[w % modulus] += 1
    return counts


def leg_a():
    print('A. r-edge engineered cutoffs (h <= 6, u to 10^50, both signs)')
    base = [1, 5, 7, 11, 13, 17, 25, 97]
    for big in (10 ** 18 + 1, 10 ** 50 + 3):
        while big % 3 == 0 or big % 2 == 0:
            big += 2
        base.append(big)
    for b in (1, -1):
        for u in base:
            if u % 3 == 0:
                continue
            for h in range(1, 7):
                modulus = 3 ** h
                pos = position_table(h, b)
                for q in (1, 2):
                    for r in (0, 1, modulus - 1):
                        total = q * modulus + r
                        anchor = v(u, total - 1, b)  # x = v_{T-1}: T exact
                        for x in (anchor - 1, anchor, anchor + 1):
                            if x < 1:
                                continue
                            got_total = count_formula(u, x, b)
                            bc = brute_children(u, x, b)
                            check(f'(I) u={u} b={b} h={h} T~{total} x-edge',
                                  got_total == len(bc))
                            vec = class_vector_independent(u, x, b, h, pos)
                            bv = brute_vector(u, x, b, h)
                            check(f'(II) u={u} b={b} h={h} T~{total} x-edge',
                                  vec == bv)


def leg_b():
    print('B. independent (II) recomputation, pseudo-random u to 10^12, h <= 5')
    state = 123456789
    us = []
    while len(us) < 40:
        state = (1103515245 * state + 12345) % (1 << 62)  # deterministic LCG
        u = state % (10 ** 12) | 1
        if u % 3 != 0:
            us.append(u)
    for b in (1, -1):
        for h in (1, 3, 5):
            pos = position_table(h, b)
            for u in us:
                for t_probe in (0, 4, 11):
                    x = v(u, t_probe, b)
                    for xx in (x - 1, x, x + 1):
                        vec = class_vector_independent(u, xx, b, h, pos)
                        bv = brute_vector(u, xx, b, h)
                        check(f'(II) indep u={u} b={b} h={h}', vec == bv)


def leg_c():
    print('C. degenerate probes: u=1 family, T=0, T=1, cousin h=3')
    for b in (1, -1):
        pos3 = position_table(3, b)
        # u = 1: v_0 = (4-1)/3 = 1 (C self-loop) / (4+1)/3 not integer? check
        u = 1
        for x in (1, 2, 3, 4, 5, 20, 84, 85, 86):
            check(f'(I) u=1 b={b} x={x}',
                  count_formula(u, x, b) == len(brute_children(u, x, b)))
            check(f'(II) u=1 b={b} x={x} h=3',
                  class_vector_independent(u, x, b, 3, pos3)
                  == brute_vector(u, x, b, 3))
        for u in (5, 7, 1009):
            if u % 3 == 0:
                continue
            v0 = v(u, 0, b)
            # T = 0 region: x just below v_0 -- all classes zero
            vec = class_vector_independent(u, v0 - 1, b, 3, pos3)
            check(f'T=0 all-zero u={u} b={b}', vec == [0] * 27
                  and count_formula(u, v0 - 1, b) == 0)
            # T = 1 exactly at x = v_0
            check(f'T=1 at v_0 u={u} b={b}', count_formula(u, v0, b) == 1)
    print('   (cousin h=3 covered inside legs A/B via b=-1, h=3..6)')


def leg_d():
    print('D. (IV)(a) mechanism at K = 5..8 (beyond filed K <= 4)')
    u, x = 5, 13
    for k in range(5, 9):
        partner = u + 2 * 3 ** k
        check(f'(IV)(a) K={k}: congruent partner, T 2 vs 0',
              (partner - u) % (2 * 3 ** k) == 0 and partner % 2 == 1
              and partner % 3 != 0
              and count_formula(u, x, 1) == 2
              and count_formula(partner, x, 1) == 0
              and brute_children(partner, x, 1) == [])


def main():
    leg_a()
    leg_b()
    leg_c()
    leg_d()
    if FAILS:
        print(f'REFUTATION CANDIDATES: {len(FAILS)}')
        return 1
    print('ATTACK FAILED TO KILL: all independent recomputations agree.')
    return 0


if __name__ == '__main__':
    sys.exit(main())
