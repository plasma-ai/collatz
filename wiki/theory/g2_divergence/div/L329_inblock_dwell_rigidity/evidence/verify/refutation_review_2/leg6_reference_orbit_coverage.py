#!/usr/bin/env python3
"""Leg 6 -- what the author's reference-orbit checks can detect.

The author's evidence check 6 runs the run-count law and a pinning
check on the orbits of 27, 26623, 82411 and 2^20 - 1. This leg
recomputes those orbits with its own code and measures the checks'
reach, so the report can say whether each leg has a failing input.

What this leg checks
--------------------
A. Each reference orbit (up to and including its first 1) has pairwise
   distinct values, the hypothesis the law needs. (The author's code
   builds a `values` set and never tests it.)
B. Pinning coverage: the number of same-block, same-full-word classes
   with at least two run entries, and for each the true 2-adic
   agreement exponent k (all entries agree mod 2^k, not mod 2^{k+1}).
   The leg checks k >= E(w) + 1 >= E_min(L) for every such class
   (the claim's pin and its sharper form). It also counts classes with
   modulus 2^{E_min} >= 4, the ones on which the author's check can
   fail at all.
C. Law reach: the largest ratio R_j(L) / cap over all realized
   (orbit, j, L >= 2), as an exact Fraction, and the per-orbit block
   counts. The leg checks the ratio is <= 1 (the law) and prints it.
   A ratio far below 1 means the author's leg cannot tell the claimed
   cap from a much smaller false one.
D. The same law on the union of all four orbits' runs (distinct
   entries across orbits are not guaranteed, so this is reported
   only, not checked).

Which input would make it fail
------------------------------
A reference orbit with a repeated value, a same-word class whose
entries disagree mod 2^{E(w)+1}, or a realized R_j(L) above the cap.

Rerun
-----
    python3 leg6_reference_orbit_coverage.py

Standard library only; exact integers and Fractions; deterministic.
Exit 0 iff every check passes. Runtime under 1 s.
"""

import sys
from fractions import Fraction

SEEDS = [27, 26623, 82411, 2**20 - 1]
FAILURES = []


def check(name, ok):
    """Record and print one named check."""
    print(f"  [{'ok' if ok else 'FAIL'}] {name}")
    if not ok:
        FAILURES.append(name)


def e_min(dwell):
    m = dwell - 1
    return m + m // 2


def w_count(limit):
    out = [1, 2, 3]
    counts = {(1, 2): 1, (2, 1): 1, (2, 2): 1}
    for _ in range(3, limit + 1):
        nxt = {}
        for (a, b), c in counts.items():
            for z in (1, 2):
                if (b == 1 and z == 1) or (a == 2 and b == 2 and z == 2):
                    continue
                nxt[(b, z)] = nxt.get((b, z), 0) + c
        counts = nxt
        out.append(sum(counts.values()))
    return out


W = w_count(200)


def t_orbit(seed):
    """Full T-orbit values from seed up to and including the first 1."""
    values = [seed]
    while values[-1] != 1:
        x = values[-1]
        values.append((3 * x + 1) // 2 if x % 2 else x // 2)
    return values


def runs(seed):
    odds = [x for x in t_orbit(seed) if x % 2]
    out = []
    i = 0
    while i < len(odds):
        j = odds[i].bit_length() - 1
        entry, word = odds[i], []
        while i + 1 < len(odds) and odds[i + 1].bit_length() - 1 == j:
            ratio = (3 * odds[i] + 1) // odds[i + 1]
            word.append(ratio.bit_length() - 1)
            i += 1
        out.append((j, entry, len(word) + 1, tuple(word)))
        i += 1
    return out


def agreement(entries):
    """Largest k with all entries equal mod 2^k."""
    base = entries[0]
    diffs = [e - base for e in entries[1:] if e != base]
    return min(((d & -d).bit_length() - 1) for d in diffs)


ok_a = ok_b = ok_c = True
nontrivial = 0
classes = 0
worst = Fraction(0)
worst_at = None
for seed in SEEDS:
    values = t_orbit(seed)
    ok_a &= len(set(values)) == len(values)
    all_runs = runs(seed)
    by_class = {}
    for j, entry, dwell, word in all_runs:
        if j >= 2:
            by_class.setdefault((j, word), []).append(entry)
    for (j, word), entries in by_class.items():
        if len(entries) < 2:
            continue
        classes += 1
        k = agreement(entries)
        ok_b &= k >= sum(word) + 1 >= e_min(len(word) + 1)
        if 2 ** e_min(len(word) + 1) >= 4:
            nontrivial += 1
            print(f"     seed {seed}: j = {j}, word {word}, {len(entries)} entries, "
                  f"agree mod 2^{k} (E_min = {e_min(len(word) + 1)}, E+1 = {sum(word) + 1})")
    blocks = {}
    for j, entry, dwell, word in all_runs:
        if j >= 2:
            blocks.setdefault(j, []).append(dwell)
    for j, dwells in blocks.items():
        for level in range(2, max(dwells) + 1):
            count = sum(1 for d in dwells if d >= level)
            cap = W[level - 1] * max(1, 2 ** (j + 1 - e_min(level)))
            ok_c &= count <= cap
            if Fraction(count, cap) > worst:
                worst, worst_at = Fraction(count, cap), (seed, j, level, count, cap)
    print(f"     seed {seed}: {len(values)} T-values, {len(all_runs)} runs, "
          f"{len(blocks)} blocks with j >= 2, max dwell {max(r[2] for r in all_runs)}")

check("reference orbits have pairwise distinct values (to the first 1)", ok_a)
print(f"     same-word classes with >= 2 entries: {classes}; with modulus >= 4: {nontrivial}")
check("same-word entries agree mod 2^{E(w)+1} >= 2^{E_min} on every class", ok_b)
print(f"     worst R_j(L)/cap = {worst} = {float(worst):.4f} at (seed, j, L, R, cap) = {worst_at}")
check("R_j(L) <= cap on every realized (orbit, j, L >= 2)", ok_c)

union = {}
for seed in SEEDS:
    for j, entry, dwell, word in runs(seed):
        if j >= 2:
            union.setdefault(j, set()).add((entry, dwell))
union_worst = Fraction(0)
for j, items in union.items():
    dwells = [d for _, d in items]
    for level in range(2, max(dwells) + 1):
        count = sum(1 for d in dwells if d >= level)
        cap = W[level - 1] * max(1, 2 ** (j + 1 - e_min(level)))
        union_worst = max(union_worst, Fraction(count, cap))
print(f"     union of the four orbits (distinct entries): worst ratio {float(union_worst):.4f}")

if FAILURES:
    print(f"FAILURES: {', '.join(FAILURES)}")
    sys.exit(1)
print("ALL CHECKS PASS")
sys.exit(0)
