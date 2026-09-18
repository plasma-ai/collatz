#!/usr/bin/env python3
"""Reviewer's remaining checks for L21.

A. Why the author straddle leg missed the threshold+1 mutation: for
   every first-dip class to j <= 16, is N_p = floor(rho/d)+1 itself a
   member of the class? Report the count. (The leg only fixes N_p to
   within the class spacing 2^j; the exact formula is algebra.)
B. Scope sentence: (3, +1) and (3, -1) never-dipped class counts
   coincide, by orbit enumeration under both maps at k = 16, and the
   class-word bijection holds under (3, -1) too.
C. Consequence sentence of (i): for every never-dipped class mod 2^k
   (k = 14), every tested member n satisfies T^j(n) > n for all
   1 <= j <= k -- so no member descends by step k, not merely 'no
   certificate'.
D. The two stated forms of never-dipped agree for 1 <= j <= k: count
   of n in [2^k, 2^(k+1)) with chi(n) > k (chi = least j >= 1 with
   3^{a_j} < 2^j, own implementation) equals the strict-form count.
   Under the literal reading including j = 0 the strict form is
   unsatisfiable: report that count too (it is 0).
"""

import sys

import numpy as np


def t_step(n, b=1):
    return n // 2 if n % 2 == 0 else (3 * n + b) // 2


def first_dip_classes(jmax):
    """Residue enumeration of first-dip classes at levels <= jmax -> {(j, s): (a, rho)}."""
    classes = {}
    for r in range(2 ** jmax):
        v = r + 2 ** jmax
        a = rho = 0
        for i in range(jmax):
            if v % 2:
                rho = 3 * rho + 2 ** i
                a += 1
                v = (3 * v + 1) // 2
            else:
                v //= 2
            j = i + 1
            if 3 ** a < 2 ** j:
                classes.setdefault((j, r % 2 ** j), (a, rho))
                break
    return classes


def survivors_vectorized(k, b):
    t = []
    for j in range(k + 1):
        a = 0
        while 3 ** a <= 2 ** j:
            a += 1
        t.append(a)
    n = np.arange(2 ** k, 2 ** (k + 1), dtype=np.int64)
    v = n.copy()
    a = np.zeros_like(v)
    alive = np.ones(v.shape, dtype=bool)
    words = np.zeros_like(v)
    for j in range(1, k + 1):
        p = v & 1
        words |= p << (j - 1)
        a += p
        v = np.where(p == 1, (3 * v + b) >> 1, v >> 1)
        alive &= a >= t[j]
    assert int(v.min()) >= 1
    return int(alive.sum()), len(np.unique(words)), alive, n


def main():
    ok = True

    def check(name, cond):
        nonlocal ok
        print(f"  [{'ok' if cond else 'FAIL'}] {name}")
        ok = ok and cond

    # A
    classes = first_dip_classes(16)
    member_hits = []
    for (j, s), (a, rho) in classes.items():
        d = 2 ** j - 3 ** a
        N = rho // d + 1
        if (N - s) % 2 ** j == 0:
            member_hits.append((j, s, N))
    print(f"  A: {len(classes)} first-dip classes to j = 16; N_p is itself a class member in "
          f"{len(member_hits)} of them: {member_hits[:10]}")
    # how far can the threshold be shifted before the straddle leg notices?
    # i.e. gap from N_p up to the first member >= N_p
    gaps = []
    for (j, s), (a, rho) in classes.items():
        d = 2 ** j - 3 ** a
        N = rho // d + 1
        above = s + ((N - s + 2 ** j - 1) // 2 ** j) * 2 ** j if N > s else s
        gaps.append(above - N)
    print(f"  A: min gap (first member >= N_p) - N_p over classes = {min(gaps)}; "
          f"a threshold formula off by +c is invisible to the straddle leg for c <= min gap")

    # B
    n_plus, distinct_plus, alive_plus, n_arr = survivors_vectorized(16, 1)
    n_minus, distinct_minus, alive_minus, _ = survivors_vectorized(16, -1)
    check("B: (3,+1) and (3,-1) never-dipped counts at k = 16 coincide "
          f"({n_plus} vs {n_minus})", n_plus == n_minus)
    check("B: class-word bijection under (3,-1) at k = 16", distinct_minus == 2 ** 16)
    check("B: N3(16) = 2114 under both", n_plus == 2114 and n_minus == 2114)
    # the never-dipped classes themselves differ between the two maps in general
    print(f"  B: number of residues never-dipped under both maps simultaneously: "
          f"{int((alive_plus & alive_minus).sum())} (classes differ; counts coincide)")

    # C
    k = 14
    cnt, _, alive, n_arr = survivors_vectorized(k, 1)
    never = n_arr[alive]
    bad = []
    for base in never:
        for m in (0, 1, 7):
            n0 = int(base) + m * 2 ** k
            v = n0
            for j in range(1, k + 1):
                v = t_step(v)
                if not v > n0:
                    bad.append((n0, j, v))
                    break
    check(f"C: every tested member of every never-dipped class mod 2^{k} ({cnt} classes, "
          f"3 members each) has T^j(n) > n for all 1 <= j <= {k}", not bad)

    # D
    def chi(n, cap):
        v = n
        coeff = 1
        for j in range(1, cap + 1):
            if v % 2:
                coeff *= 3
            v = t_step(v)
            if coeff < 2 ** j:
                return j
        return None  # > cap

    chi_gt = sum(1 for n in range(2 ** k, 2 ** (k + 1)) if chi(n, k) is None)
    check(f"D: #{{n in [2^{k}, 2^{k+1}) : chi(n) > {k}}} = {chi_gt} equals the strict-form count {cnt}",
          chi_gt == cnt)
    literal = sum(1 for n in range(2 ** k, 2 ** (k + 1))
                  if all(3 ** 0 > 2 ** 0 for _ in (0,)))  # j = 0 term alone kills every n
    check(f"D: literal reading with j = 0 included leaves {literal} never-dipped classes (unsatisfiable)",
          literal == 0)

    print("ALL PASS" if ok else "SOME FAIL")
    sys.exit(0 if ok else 1)


if __name__ == '__main__':
    main()
