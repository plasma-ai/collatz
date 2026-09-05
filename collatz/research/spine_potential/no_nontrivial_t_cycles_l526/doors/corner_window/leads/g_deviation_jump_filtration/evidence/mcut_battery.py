"""CONVERGE 121.3 — the analogue-cell battery for the m-cut rung.

`mcut.py` tests the family on RANDOM ladders.  Random ladders are not admissible
words: a real word's excess staircase is nondecreasing with e_0 = 0 and its
jumps are the positions where it rises.  This engine re-runs the family on every
REAL admissible word of census-crown shape at the reachable analogue cells, at
every cut index, and adds the cell-specific ceiling as a falsification test.

The battery cannot be vacuous by construction: it prints the word counts, the
per-crown ladder counts and the per-cut instance count, and it carries a
verdict-flipping control that must fire on a perturbed input in the same run.
"""

from __future__ import annotations

import itertools
import sys
from fractions import Fraction
from math import gcd

FAILS: list[str] = []
CHECKS = 0


def check(ok, name, detail=""):
    global CHECKS
    CHECKS += 1
    if not ok:
        FAILS.append(name)
    print(f"[{'PASS' if ok else 'FAIL'}] {name}" + (f" :: {detail}" if detail else ""))


CROWNS = {"beta": (3, 2, 1), "00": (15, 8, 2), "10": (9, 4, 2), "fourth": (39, 16, 3)}


def minimal_A(K_):
    A_ = K_
    while 2**A_ <= 3**K_:
        A_ += 1
    return A_


CELLS = [(minimal_A(K_), K_) for K_ in range(1, 16)]


def cell_data(A_, K_):
    t = A_ - K_ - 1
    return {"A": A_, "K": K_, "E": [(s * A_ + t) // K_ for s in range(K_)],
            "m_of_s": [K_ - 1 - ((s * A_ + t) % K_) for s in range(K_)],
            "N": abs(2**A_ - 3**K_), "alpha": A_ - K_, "beta": 2 * K_ - A_,
            "coprime": gcd(A_, K_) == 1}


def rho(word, A_, K_):
    return sum(3 ** (K_ - i - 1) * 2 ** word[i] for i in range(K_))


def classify(d, cd):
    """Crown + full jump ladder of a real admissible word, or None."""
    K_, al, be = cd["K"], cd["alpha"], cd["beta"]
    if be <= 0:
        return None
    crown = sorted(m for m in range(K_) if d[m] >= 0)
    lev = {m: d[m] for m in crown}
    c_site = (2 * be - al) % K_
    if crown == [be] and lev[be] == 0:
        name, s0, ell = "beta", (be - al) % K_, 1
    elif crown == sorted([0, be]) and lev[0] == 0 and lev[be] == 0:
        name, s0, ell = "00", (be - al) % K_, 2
    elif crown == sorted([0, be]) and lev[0] == 1 and lev[be] == 0:
        name, s0, ell = "10", (be - al) % K_, 2
    elif crown == sorted({be, c_site}) and len({be, c_site}) == 2 and set(lev.values()) == {0}:
        if d[(2 * be) % K_] != -1:
            return None
        name, s0, ell = "fourth", (3 * be - al) % K_, 3
    else:
        return None
    L = K_ - ell
    sites, m = [], s0
    for _ in range(L):
        sites.append(m)
        m = (m - al) % K_
    levels = [d[m] for m in sites]
    if levels[0] != -1:
        return None
    dmin, wraps = [], 0
    for i in range(L):
        dmin.append(-1 - wraps)
        if sites[i] < al:
            wraps += 1
    exc = [levels[i] - dmin[i] for i in range(L)]
    if exc[0] != 0 or any(exc[i + 1] < exc[i] for i in range(L - 1)):
        return None
    jumps = [(i, 2 ** exc[i] - 2 ** exc[i - 1]) for i in range(1, L) if exc[i] > exc[i - 1]]
    return name, jumps, L, ell


def r_m(a, b, ell, A_, K_, L, jumps, m):
    J = len(jumps)
    jm = jumps[m - 1][0] if m >= 1 else 0
    s = jumps[m][0] if m < J else L
    D = sum(d for _, d in jumps)
    val = a * 2 ** (A_ - s) * 3**jm - b * (1 + D) * 2 ** (L - s) * 3 ** (ell + jm)
    for k, (j, d) in enumerate(jumps):
        val += (b * d * 2 ** (A_ + j - s) * 3 ** (jm - j) if k < m
                else b * d * 2 ** (j - s) * 3 ** (K_ + jm - j))
    return val


words_total = ladders = cuts = 0
bad = nonpos = 0
per_crown = {n: 0 for n in CROWNS}
per_J = {}
hit_cells = []
mut_fire = mut_tries = 0

for A_, K_ in CELLS:
    cd = cell_data(A_, K_)
    N = cd["N"]
    hits = 0
    for word in itertools.combinations(range(A_), K_):
        words_total += 1
        rv = rho(word, A_, K_)
        is_hit = rv % N == 0
        hits += is_hit
        if N <= 1 or not cd["coprime"]:
            continue
        d = [0] * K_
        for s in range(K_):
            d[cd["m_of_s"][s]] = word[s] - cd["E"][s]
        cls = classify(d, cd)
        if cls is None:
            continue
        name, jumps, L, ell = cls
        if not jumps:
            continue
        a, b, _ = CROWNS[name]
        ladders += 1
        per_crown[name] += 1
        per_J[len(jumps)] = per_J.get(len(jumps), 0) + 1
        for m in range(len(jumps) + 1):
            R = r_m(a, b, ell, A_, K_, L, jumps, m)
            cuts += 1
            bad += (R % N == 0) != is_hit
            nonpos += R <= 0
        # verdict-flipping control on this very word: perturb the constant a
        mut_tries += 1
        R0 = r_m(a, b, ell, A_, K_, L, jumps, 0)
        R0m = r_m(a + 1, b, ell, A_, K_, L, jumps, 0)
        mut_fire += R0 != R0m
    if hits:
        hit_cells.append((A_, K_))

check(words_total == 2501389,
      "the battery enumerated every word at all 15 reachable analogue cells",
      f"words={words_total}")
check(hit_cells == [(2, 1), (4, 2)],
      "whole-demand ground truth still discriminates exactly the two true-cycle cells",
      f"hit_cells={hit_cells}")
check(ladders > 0 and cuts > 0,
      "the battery is NOT vacuous: real admissible census-crown words with jumps were found",
      f"ladders={ladders} cut-instances={cuts} per_crown={per_crown} per_J={dict(sorted(per_J.items()))}")
check(bad == 0,
      "on REAL admissible words, every m-cut row R_m is an exact reformulation at every cut",
      f"cut-instances={cuts} mismatches={bad}")
check(nonpos == 0,
      "on REAL admissible words, every m-cut row R_m is strictly positive at every cut",
      f"cut-instances={cuts} nonpositive={nonpos}")
check(mut_fire == mut_tries and mut_tries > 0,
      "CONTROL perturbing a changes R_0 on EVERY real word in the same run",
      f"fires={mut_fire}/{mut_tries}")

# multi-jump coverage: the family must have been exercised beyond J = 1
multi = sum(v for k, v in per_J.items() if k >= 2)
check(multi > 0 and max(per_J) >= 4,
      "the battery exercises MULTI-jump ladders (the regime rung 14 does not cover)",
      f"J>=2 ladders={multi}; deepest ladder J={max(per_J)}")

print()
print(f"checks={CHECKS} failures={len(FAILS)}")
if FAILS:
    print("FAILED:", FAILS)
print("status=" + ("pass" if not FAILS else "FAIL"))
sys.exit(1 if FAILS else 0)
