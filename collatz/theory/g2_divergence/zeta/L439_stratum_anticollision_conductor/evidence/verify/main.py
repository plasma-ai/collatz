#!/usr/bin/env python3
"""V11 original attack on L439: independent conductor route + depth.

Two legs the filed evidence does not have:

1. HASH ROUTE, DEPTH A <= 18 (filed full mode stops at A = 12, and
   uses pairwise v2): the conductor claim is equivalent to
   (i) the map V -> C(V) mod 2^{A-1} being collision-free within
   every stratum, and (ii) a collision existing mod 2^{A-2} in every
   stratum with 1 <= k <= A - 1. We check both by bucket counting
   (linear in 2^A, no pairwise loop, no v2 calls) for A in [2, 18].
   A genuinely different computational route to the same theorem.

2. PAIRWISE EQUALITY AT A = 13 (one beyond the filed sweep), middle
   strata k in {5, 6, 7, 8}: v2(C(V) - C(W)) == first-differ index
   for every same-stratum pair, bound A - 2, per-stratum max
   == A - 2.

Exit 1 with a witness on any failure.
"""
import sys
from itertools import combinations


def v2(n):
    return (n & -n).bit_length() - 1


def strata_C(A):
    strata = [[] for _ in range(A + 1)]
    for mask in range(1 << A):
        C, k = 0, 0
        for i in range(A - 1, -1, -1):
            if (mask >> i) & 1:
                C += 3 ** k << i
                k += 1
        strata[k].append((mask, C))
    return strata


fails = 0


def chk(cond, msg):
    global fails
    if not cond:
        fails += 1
        print(f'[FAIL] {msg}')


# leg 1: hash route, A <= 18
for A in range(2, 19):
    strata = strata_C(A)
    m_inj, m_col = (1 << (A - 1)) - 1, (1 << (A - 2)) - 1
    for k in range(A + 1):
        seen_inj, seen_col = set(), set()
        col_found = False
        for mask, C in strata[k]:
            r = C & m_inj
            chk(r not in seen_inj,
                f'collision mod 2^(A-1): A={A} k={k} C-res={r}')
            seen_inj.add(r)
            rc = C & m_col
            if rc in seen_col:
                col_found = True
            seen_col.add(rc)
        if 1 <= k <= A - 1:
            chk(col_found,
                f'no collision mod 2^(A-2) in stratum A={A} k={k} '
                f'-- conductor would be < A - 1')
    print(f'A={A}: injective mod 2^{A-1}, collides mod 2^{A-2} '
          f'in all {A - 1} nondegenerate strata')

# leg 2: pairwise equality at A = 13, middle strata
A = 13
strata = strata_C(A)
for k in (5, 6, 7, 8):
    mx = -1
    for (mv, cv), (mw, cw) in combinations(strata[k], 2):
        s = v2(cv - cw)
        first = v2(mv ^ mw)  # first differing letter index
        chk(s == first,
            f'equality fails: A={A} k={k} V={mv:013b} W={mw:013b} '
            f'v2={s} first={first}')
        chk(s <= A - 2, f'bound fails: A={A} k={k} v2={s}')
        mx = max(mx, s)
    chk(mx == A - 2, f'per-stratum max {mx} != {A - 2} at k={k}')
    print(f'A=13 k={k}: {len(strata[k])} words, all pairs OK, '
          f'max v2 = {mx}')

if fails:
    print(f'{fails} FAILURES')
    sys.exit(1)
print('CONDUCTOR CONFIRMED to A = 18 by hash route; '
      'equality exhaustive at A = 13 middle strata')
