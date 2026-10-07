#!/usr/bin/env python3
"""Leg A of the L199 refutation review: lemma, boundary and anchor.

Independent of the author program. Exact integer arithmetic only.

Route. The author program checks the window bijection by iterating the
map on one representative per class and collecting (word, endpoint)
pairs. This leg instead uses the lift identity: for x == r mod 2^k
with the k-window word of r having o odd letters,
    T^k(x) = T^k(r) + 3^o (x - r) / 2^k,
so the class r mod 2^(k+d) fixes the word and T^k(x) mod 2^d on every
member, and the map is injective because distinct classes either
differ mod 2^k (different words: the first differing bit of r yields
a differing letter) or agree mod 2^k and differ in (x - r)/2^k mod
2^d, which 3^o (a unit) carries to distinct endpoints mod 2^d. The leg
checks the identity on random lifts and injectivity exhaustively for
every k + d <= 14, plus:

- the guaranteed-membership boundary at every n in 2..16 and every
  modulus exponent M in 0..n+3;
- the anchor class C_n = {x == 2^n - 1 mod 2^n} through the closed
  form x_j + 1 = 3^j (x_0 + 1) / 2^j along the all-odd word, for
  n up to 64 and lifts, and the mod 2^(n+e) variant for e up to 20;
- the restricted-reading corollary: no class mod 2^M with M <= n - 1
  guarantees an odd horizon endpoint (depth >= 1) on all members,
  exhaustively for n <= 12 (pigeonhole through the lemma);
- the anchor family as a one-class-per-scale family with a member
  guaranteed at every scale and class-guaranteed depth >= 1, which is
  the counterexample to the proof's step "k0 + d <= n - 1 forces
  d = 0" read with the proof's own family description.

Run from the repository root:
    uv run --no-sync python \
      wiki/theory/wall/wallb/d2_d3/L199_depth_budget_law/evidence/verify/refutation_review/leg_a_lemma_boundary.py
"""

import random
import sys

from tools import Checker


def nu2(n):
    assert n != 0
    return (n & -n).bit_length() - 1


def step(x):
    return (3 * x + 1) // 2 if x % 2 else x // 2


def window(x, k):
    """Return (word as int with letter i at bit i, odd count, endpoint)."""
    w, o = 0, 0
    for i in range(k):
        if x % 2:
            w |= 1 << i
            o += 1
        x = step(x)
    return w, o, x


def main():
    checker = Checker()
    rng = random.Random(199)

    # lift identity on random lifts
    ok = True
    for _ in range(3000):
        k = rng.randrange(0, 40)
        r = rng.randrange(0, 1 << k) if k else 0
        t = rng.randrange(0, 1 << 60)
        x = r + (t << k)
        wr, o, er = window(r, k)
        wx, ox, ex = window(x, k)
        ok = ok and wx == wr and ox == o and ex == er + 3 ** o * t
    checker.check('lift identity T^k(r + 2^k t) = T^k(r) + 3^o t, same '
                  'word, on 3000 random lifts (k < 40, t < 2^60)', ok)

    # bijection, exhaustive for every k + d <= 14
    ok = True
    for kd in range(0, 15):
        for k in range(0, kd + 1):
            d = kd - k
            seen = set()
            for r in range(1 << kd):
                w, _, e = window(r, k)
                seen.add((w, e % (1 << d)))
            ok = ok and len(seen) == 1 << kd
    checker.check('window map Z/2^(k+d) -> {0,1}^k x Z/2^d injective (so '
                  'bijective) for every k, d with k + d <= 14', ok)

    # guaranteed-membership boundary
    ok = True
    for n in range(2, 17):
        lo, hi = 1 << (n - 1), 1 << n
        for m in range(0, n + 4):
            mod = 1 << m
            counts = [0] * mod
            for x in range(lo, hi):
                counts[x % mod] += 1
            every = min(counts) >= 1
            ok = ok and (every == (m <= n - 1))
            if m <= n - 1:
                ok = ok and set(counts) == {(hi - lo) // mod}
            else:
                ok = ok and max(counts) == 1
                # a class has its member iff its residue is in the block
                ok = ok and all((counts[r] == 1) == (lo <= r < hi)
                                for r in range(mod))
    checker.check('every class mod 2^M meets [2^(n-1), 2^n) iff M <= n - 1;'
                  ' for M > n - 1 a class has one member exactly when its '
                  'least residue lies in the block (n = 2..16, M = 0..n+3)',
                  ok)

    # anchor class closed form and variant
    ok = True
    for n in range(2, 65):
        x0 = (1 << n) - 1
        for j in (0, 1, 3, 7):
            x = x0 + (j << n)
            w, o, e = window(x, n - 1)
            ok = ok and w == (1 << (n - 1)) - 1 and o == n - 1
            ok = ok and e + 1 == 3 ** (n - 1) * (x + 1) // (1 << (n - 1))
            ok = ok and e % 2 == 1
        ok = ok and nu2(window(x0, n - 1)[2] + 1) == 1
        for e_ in (0, 1, 5, 20):
            mod = 1 << (n + e_)
            base = window(x0, n - 1)[2]
            for j in (1, 2, 9):
                ex = window(x0 + j * mod, n - 1)[2]
                ok = ok and (ex - base) == j * 3 ** (n - 1) * (1 << (e_ + 1))
    checker.check('anchor C_n: word 1^(n-1), odd endpoint on every lift, '
                  'anchor depth exactly 1; mod 2^(n+e) lifts move the '
                  'endpoint by 3^(n-1) 2^(e+1) (n = 2..64, e <= 20)', ok)

    # restricted reading: no class mod 2^M, M <= n - 1, forces depth >= 1
    ok = True
    for n in range(2, 13):
        k0 = n - 1
        for m in range(0, n):
            mod = 1 << m
            # members of the class split into classes mod 2^(k0+1); each
            # sub-class fixes the endpoint parity; check both occur
            par = [set() for _ in range(mod)]
            for s in range(1 << (k0 + 1)):
                par[s % mod].add(window(s, k0)[2] % 2)
            ok = ok and all(p == {0, 1} for p in par)
    checker.check('restricted reading holds: no class mod 2^M with M <= '
                  'n - 1 guarantees an odd horizon endpoint on all its '
                  'members (n = 2..12, every M)', ok)

    # the anchor family against the proof's corollary step
    ok = True
    for n in range(2, 65):
        lo, hi = 1 << (n - 1), 1 << n
        x0 = (1 << n) - 1
        ok = ok and lo <= x0 < hi and x0.bit_length() - 1 == n - 1
        for j in (1, 4, 11):
            e = window(x0 + (j << n), n - 1)[2]
            ok = ok and nu2(e + 1) >= 1
    checker.check('the anchor family C_n is one residue class per scale, '
                  'its member 2^n - 1 lies in the scale block at every '
                  'scale (window k0 = n - 1), and every member has horizon '
                  'endpoint depth >= 1: d = 1 with k0 + d = n (n = 2..64)',
                  ok)

    sys.exit(checker.finish())


if __name__ == '__main__':
    main()
