#!/usr/bin/env python3
"""Reviewer's independent audit of L21 clause (iii) by residue
enumeration (not the author's DFS).

For J = JMAX, walk every residue r in [0, 2^J) through the actual
shortcut map from the positive representative r + 2^J, recording the
parity word, the odd-step count a_j and rho_j by the recurrence
rho -> 3 rho + 2^i at odd step i. Find the first level j <= J at which
3^{a_j} < 2^j (first dip). Group by class mod 2^j (dedupe), so every
first-dip class at level j <= J is enumerated exactly once, and:

  * d = 2^j - 3^a > 0;
  * N = rho // d + 1;
  * for members n = s + m 2^j, m = 0..M (skipping n = 0), compare the
    exact orbit T^j(n) computed by iterating the map (not the affine
    identity) against n: T^j(n) < n iff n >= N; equality T^j(n) = n
    iff n d = rho;
  * for i < j, T^i(n) > n for every such member (no earlier descent);
  * the affine identity T^j(n) = (3^a n + rho)/2^j holds exactly.

Then the n = 1 data: word (1, 0), class 1 mod 4, first dip j = 2,
a = 1, rho = 1, d = 1, N = 2, T^2(1) = 1 = n, and the census of tight
members n d = rho over all first-dip classes at levels <= J.
Also: the count of first-dip classes per level is compared with the
statement-independent identity FD(j) = f_{j-1}(a_j) is NOT used here;
we only report the per-level counts for cross-reading.
"""

import sys

JMAX = 14
MEMBERS = 6


def t_step(n):
    return n // 2 if n % 2 == 0 else (3 * n + 1) // 2


def main():
    ok = True

    def check(name, cond):
        nonlocal ok
        print(f"  [{'ok' if cond else 'FAIL'}] {name}")
        ok = ok and cond

    classes = {}  # (j, s) -> (a, rho)
    never_dipped = 0
    for r in range(2 ** JMAX):
        n = r + 2 ** JMAX
        v = n
        a = 0
        rho = 0
        first = None
        for i in range(JMAX):
            if v % 2 == 1:
                rho = 3 * rho + 2 ** i
                a += 1
                v = (3 * v + 1) // 2
            else:
                v //= 2
            j = i + 1
            if 3 ** a < 2 ** j:
                first = (j, a, rho)
                break
        if first is None:
            never_dipped += 1
            continue
        j, a, rho = first
        key = (j, r % 2 ** j)
        if key in classes:
            assert classes[key] == (a, rho), (key, classes[key], (a, rho))
        else:
            classes[key] = (a, rho)
    check(f"never-dipped residues mod 2^{JMAX}: {never_dipped}", True)
    per_level = {}
    for (j, s) in classes:
        per_level[j] = per_level.get(j, 0) + 1
    print("  first-dip classes per level:", dict(sorted(per_level.items())))
    check(f"first-dip levels <= {JMAX} are exactly bit_length(3^a)",
          set(per_level) == {(3 ** a).bit_length() for a in range(JMAX)
                             if (3 ** a).bit_length() <= JMAX})
    # partition: every residue mod 2^J is never-dipped or refines exactly one first-dip class
    check("partition of residues: never_dipped + sum_j FD(j) 2^(J-j) = 2^J",
          never_dipped + sum(c * 2 ** (JMAX - j) for j, c in per_level.items())
          == 2 ** JMAX)

    d_bad = []
    threshold_bad = []
    earlier_bad = []
    affine_bad = []
    tight = []
    for (j, s), (a, rho) in sorted(classes.items()):
        d = 2 ** j - 3 ** a
        if d <= 0:
            d_bad.append((j, s))
            continue
        N = rho // d + 1
        for m in range(MEMBERS + 1):
            n = s + m * 2 ** j
            if n == 0:
                continue
            v = n
            for i in range(1, j + 1):
                v = t_step(v)
                if i < j and not (v > n):
                    earlier_bad.append((j, s, n, i, v))
            if (3 ** a * n + rho) % 2 ** j != 0 or v != (3 ** a * n + rho) // 2 ** j:
                affine_bad.append((j, s, n))
            descends = v < n
            if descends != (n >= N):
                threshold_bad.append((j, s, n, N, v))
            if v == n:
                tight.append((j, s, n, a, rho, d))
                if n * d != rho:
                    threshold_bad.append(('tight-mismatch', j, s, n))
        # also test the exact straddle: n = N and n = N - 2^j if members
        for n in (N, N - 2 ** j):
            if n < 1 or (n - s) % 2 ** j != 0:
                continue
            v = n
            for _ in range(j):
                v = t_step(v)
            if (v < n) != (n >= N):
                threshold_bad.append(('straddle', j, s, n, N, v))
    check(f"d_p > 0 for all {len(classes)} first-dip classes, j <= {JMAX}", not d_bad)
    check(f"threshold form T^j(n) < n iff n >= floor(rho/d)+1 on {MEMBERS+1} members per class and the straddle pair",
          not threshold_bad)
    check("no earlier descent: T^i(n) > n for i < j on every tested member", not earlier_bad)
    check("affine identity T^j(n) = (3^a n + rho)/2^j exact on every tested member", not affine_bad)
    print("  tight members (T^j(n) = n):", tight)
    check("the only tight member found is n = 1 in class (j=2, s=1, a=1, rho=1, d=1)",
          tight == [(2, 1, 1, 1, 1, 1)])
    if threshold_bad:
        print("   threshold_bad:", threshold_bad[:10])

    # n = 1 by hand
    v = 1
    word = []
    for _ in range(2):
        word.append(v % 2)
        v = t_step(v)
    check("n = 1: word (1, 0), T^2(1) = 1", word == [1, 0] and v == 1)
    check("n = 1 class (2, 1) has (a, rho) = (1, 1), d = 1, N = 2",
          classes[(2, 1)] == (1, 1) and 2 ** 2 - 3 == 1 and 1 // 1 + 1 == 2)
    # sigma(1) undefined: orbit of 1 is 1, 2, 1, 2, ... never below 1
    orbit = [1]
    for _ in range(10):
        orbit.append(t_step(orbit[-1]))
    check("orbit of 1 never drops below 1 (sigma(1) undefined)", min(orbit) == 1
          and orbit[:4] == [1, 2, 1, 2])
    # chi(1) = 2 by hand: a_1 = 1 (3 > 2), a_2 = 1 (3 < 4)
    check("chi(1) = 2 by hand", (3 ** 1 > 2 ** 1) and (3 ** 1 < 2 ** 2))

    print("ALL PASS" if ok else "SOME FAIL")
    sys.exit(0 if ok else 1)


if __name__ == '__main__':
    main()
