#!/usr/bin/env python3
"""V3 independent attack harness for L106 (deviation cell derivation).

Re-implemented from the statement alone (no affine shortcuts on the
direct side). Legs:
A. FULL-RANGE direct verification of the m = 3 table: both rigs
   simulated step-by-step for EVERY class at l = 15..20, j <= 7 --
   the region the filed evidence's direct leg (l <= 14) does not
   reach; the count differences must equal the recorded cells
   ((16,6) and (17,6) live here).
B. Fresh-m trichotomy: for m in {7, 9, 11, 13} (never touched by the
   filed evidence), the column-opening predictions from the closed
   form c* = (m^l - 2^l)/(m - 2), s* = -c* m^{-l} mod 2^l,
   u* = (m^l s* + c*)/2^l are compared against DIRECT two-rig
   simulation at l <= 10, j <= 5: zero cells below d_j = ord_{2^j}(m),
   and Delta(d_j, j) = trichotomy(u* mod 2^j).
C. Mutation-grade cross-check on the dictionary at fresh m: the
   window-pinned state sets equal simulated state sets for m = 7, 9
   at l <= 9 (set equality; a wrong window edge or congruence side
   would break it).
Exit 0 iff the attack fails to kill.
"""

import sys

FAILS = []


def check(label, ok):
    print(('  [KILL] ' if not ok else '  [ok] ') + label)
    if not ok:
        FAILS.append(label)


def ord2j(m, j):
    mod = 1 << j
    k, p = 1, m % mod
    while p != 1:
        p = p * m % mod
        k += 1
    return k


def direct_delta(l, m, j_max):
    """Delta(l, j) for j <= j_max by raw per-class simulation, both rigs."""
    sets_plus = [set() for _ in range(j_max + 1)]
    sets_minus = [set() for _ in range(j_max + 1)]
    top = 1 << l
    for s in range(top):
        n_p = n_m = s
        a_p = a_m = 0
        for _ in range(l):
            if n_p & 1:
                n_p = (m * n_p + 1) >> 1
                a_p += 1
            else:
                n_p >>= 1
            if n_m & 1:
                n_m = (m * n_m - 1) >> 1
                a_m += 1
            else:
                n_m >>= 1
        for j in range(1, j_max + 1):
            mod = 1 << j
            sets_plus[j].add((pow(m, a_p, mod), n_p % mod))
            sets_minus[j].add((pow(m, a_m, mod), n_m % mod))
    return {j: len(sets_minus[j]) - len(sets_plus[j])
            for j in range(1, j_max + 1)}


CELLS_M3 = {
    (1, 1): 1, (2, 2): 1, (2, 3): 1, (3, 2): 1, (3, 3): 1, (4, 4): 1,
    (5, 4): 1, (6, 4): 1, (8, 5): 1, (9, 5): 1, (16, 6): 1, (17, 6): 1,
}


def leg_a():
    print('A. m=3 direct table, l = 15..20, j <= 7 (untested region)')
    for l in range(15, 18 if '--quick' in sys.argv[1:] else 21):
        deltas = direct_delta(l, 3, 7)
        for j in range(1, 8):
            expect = CELLS_M3.get((l, j), 0)
            check(f'm=3 direct Delta({l},{j}) = {expect}',
                  deltas[j] == expect)


def leg_b():
    print('B. fresh-m trichotomy, m in {7, 9, 11, 13}, l <= 10, j <= 5')
    for m in (7, 9, 11, 13):
        tables = {l: direct_delta(l, m, 5) for l in range(1, 11)}
        for j in range(1, 6):
            dj = ord2j(m, j)
            if dj > 10:
                continue
            for l in range(1, dj):
                check(f'm={m} j={j}: zero below opening (l={l})',
                      tables[l][j] == 0)
            mod = 1 << dj
            cstar = (m ** dj - mod) // (m - 2)
            sstar = (-cstar * pow(m, -dj, mod)) % mod
            ustar = (m ** dj * sstar + cstar) >> dj
            r = ustar % (1 << j)
            expect = 1 if r == 0 else (-1 if r == 1 else 0)
            check(f'm={m} j={j}: opening Delta({dj},{j}) = trichotomy '
                  f'{expect} (u* mod 2^{j} = {r})',
                  tables[dj][j] == expect)


def leg_c():
    print('C. dictionary set-equality at fresh m (7, 9), l <= 9')
    for m in (7, 9):
        ok = True
        for l in range(1, 10):
            mod = 1 << l
            # all word constants by the doubling recursion
            consts = [(0, 0)]
            for i in range(l):
                consts += [(a + 1, m * c + (1 << i)) for (a, c) in consts]
            dict_states = set()
            for a, c in consts:
                if a == 0:
                    continue
                ma = m ** a
                r = c * pow(mod, -1, ma) % ma
                lo = -(-c // mod)
                u = lo + (r - lo) % ma
                dict_states.add((a, u))
            sim = set()
            for s in range(mod):
                n, aa = s, 0
                for _ in range(l):
                    if n & 1:
                        n, aa = (m * n + 1) >> 1, aa + 1
                    else:
                        n >>= 1
                if aa >= 1:
                    sim.add((aa, n))
            ok &= dict_states == sim
        check(f'window dictionary == simulation, m={m}, l <= 9', ok)


def main():
    leg_a()
    leg_b()
    leg_c()
    if FAILS:
        print(f'REFUTATION CANDIDATES: {len(FAILS)}')
        return 1
    print('ATTACK FAILED TO KILL: all independent recomputations agree.')
    return 0


if __name__ == '__main__':
    sys.exit(main())
