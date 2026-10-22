#!/usr/bin/env python3
"""L341 census-core evidence: exhaustive orbit-free window census.

For every odd x in B_j = [2^j, 2^{j+1}) whose Syracuse step
x -> (3x+1)/2^v lands below 2^j, follow the excursion to its first
return to B_j and record the window's gap g, valuation sum E, and
word (v_1, ..., v_g).  Exact-integer verdicts on every returned
window:

  C1  pin: 2^(E+1) > 3^g.
  C2  word rigidity: exits sharing a word are congruent mod 2^E,
      and the per-word exit count is <= 2^max(j-E,0) + 1.
  C3  Theorem T3: per (g,E) cell, count <= C(E-1,g-1) *
      (2^max(j-E,0) + 1).
  C4  cheap-E confinement: 2^E < 4*3^g (excess < 2) implies
      E - floor(g log2 3) in {0, 1, 2}.
  C5  no-skip: every first return lands in B_j.

Runs j = 10, 12, 14 by default (< 1 min); --quick runs j = 10, 12 only
(seconds), reduced coverage. --full is accepted and runs the default.
Exit 0 iff every check passes on every window.
"""

import sys
from collections import defaultdict
from math import comb

STEPCAP = 100000


def v2(n):
    return (n & -n).bit_length() - 1


def census(j):
    """Exhaustive down-window census of B_j. Returns failure list."""
    lo, hi = 1 << j, 1 << (j + 1)
    fails = []
    cells = defaultdict(int)     # (g, E) -> exit count
    words = defaultdict(list)    # word -> [exit x]
    n_windows = 0
    for x in range(lo + 1, hi, 2):
        t = 3 * x + 1
        v = v2(t)
        y = t >> v
        if y >= lo:
            continue                      # stays or ascends: not a down-exit
        g, E, w = 1, v, [v]
        for _ in range(STEPCAP):
            if y == 1:                    # absorbed at the fixed point
                g = None
                break
            t = 3 * y + 1
            vv = v2(t)
            y = t >> vv
            g += 1
            E += vv
            w.append(vv)
            if y >= lo:
                break
        if g is None:
            continue                      # never returns: no window
        n_windows += 1
        if y >= hi:
            fails.append(f"C5 skip: j={j} exit={x} returns at {y} >= 2^{j + 1}")
        if not (1 << (E + 1)) > 3 ** g:
            fails.append(f"C1 pin: j={j} exit={x} g={g} E={E}")
        if (1 << E) < 4 * 3 ** g:         # cheap window: excess D < 2
            floor_glog3 = (3 ** g).bit_length() - 1
            if E - floor_glog3 not in (0, 1, 2):
                fails.append(f"C4 confinement: j={j} exit={x} g={g} E={E} "
                             f"floor(g log2 3)={floor_glog3}")
        cells[(g, E)] += 1
        words[tuple(w)].append(x)
    for w, xs in words.items():
        E = sum(w)
        cap = (1 << max(j - E, 0)) + 1
        if len(xs) > cap:
            fails.append(f"C2 word count: j={j} word={w} count={len(xs)} > {cap}")
        if any((x0 - xs[0]) % (1 << E) for x0 in xs):
            fails.append(f"C2 congruence: j={j} word={w} exits not congruent mod 2^{E}")
    for (g, E), n in cells.items():
        cap = comb(E - 1, g - 1) * ((1 << max(j - E, 0)) + 1)
        if n > cap:
            fails.append(f"C3 T3 bound: j={j} (g,E)=({g},{E}) count={n} > {cap}")
    print(f"j={j}: {n_windows} windows, {len(cells)} (g,E) cells, "
          f"{len(words)} words, {len(fails)} failures")
    return fails


def main():
    levels = [10, 12] + ([] if "--quick" in sys.argv[1:] else [14])
    fails = []
    for j in levels:
        fails += census(j)
    for f in fails:
        print("FAIL " + f)
    print(("GREEN" if not fails else "RED") +
          f": census core C1-C5 over j in {levels}")
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
