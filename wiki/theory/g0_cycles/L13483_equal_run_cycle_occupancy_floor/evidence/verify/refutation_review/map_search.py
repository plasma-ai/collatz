#!/usr/bin/env python3
"""Map-side search for small cycles of x -> (3x+q)/2, x/2 with the claim's shape.

Second reviewer route for L13483. The author's census and the reviewer's
word-side census both start from a gap word; their reduced cycles have
a_min + 1 > 2^(j lam) at every level j the count concerns, so the count's
nontrivial branch (s > 0) is never reached there. This search starts from the
map instead: for each odd q <= Q_MAX, each run length k and each odd a up to
a bound, it iterates the integer map step by step from x = 2^k a - q and keeps
x when the orbit returns to x through circuits of exactly k odd steps and l or
l + 1 even steps, never passing a circuit start below x (so x is the least
element of the cycle). Only reduced cycles, gcd(x, q) = 1, are kept. Every
cycle found goes through the same checks as the word-side census (module
indep_census, beside this file), which read the circuit starts off the orbit.

Small a is what the count needs: s > 0 means a_min + 1 < 2^(j lam).

Run from the repository root, with indep_census.py beside this file:
    nice -n 19 uv run --no-sync python wiki/theory/g0_cycles/\
L13483_equal_run_cycle_occupancy_floor/evidence/verify/refutation_review/\
map_search.py
"""

import sys
from math import gcd

from indep_census import (check_cycle, lam_of, lyndon_by_length, new_stats,
                          report, word_cycle)

Q_MAX = 511
K_RANGE = range(2, 11)
A_CAP = 1 << 13
CIRCUIT_CAP = 400


def follow(x, q, k, ell):
    """Return the orbit if x is the least element of a cycle of the shape."""
    orbit = []
    y = x
    for _ in range(CIRCUIT_CAP):
        for _step in range(k):
            if y % 2 == 0:
                return None
            orbit.append(y)
            y = (3 * y + q) // 2
        g = 0
        while y % 2 == 0:
            orbit.append(y)
            y //= 2
            g += 1
            if g > ell + 1:
                return None
        if g < ell or y < x:
            return None
        if y == x:
            return orbit
    return None


def self_test():
    """Check that follow() recovers word-side cycles from their least element."""
    lyndon = lyndon_by_length(7)
    found = 0
    for k in range(2, 7):
        ell = lam_of(k) - k
        for m in range(1, 8):
            for word in lyndon[m]:
                built = word_cycle(k, word)
                if built is None:
                    continue
                orbit, q = built
                x_min = min(orbit)
                again = follow(x_min, q, k, ell)
                assert again is not None and sorted(again) == sorted(orbit)
                found += 1
    print(f"self-test: follow() recovers all {found} word-side cycles "
          f"(k = 2..6, m = 1..7) from their least elements")


def main():
    """Search, check every cycle found, and return the exit status."""
    self_test()
    stats = new_stats()
    by_shape = {}
    tried = 0
    for k in K_RANGE:
        lam = lam_of(k)
        ell = lam - k
        a_max = min(1 << (2 * lam), A_CAP)
        for q in range(1, Q_MAX + 1, 2):
            for a in range(1, a_max, 2):
                x = (a << k) - q
                if x <= 0 or gcd(x, q) != 1:
                    continue
                tried += 1
                orbit = follow(x, q, k, ell)
                if orbit is None:
                    continue
                if check_cycle(orbit, q, stats):
                    m = sum(1 for i in range(len(orbit))
                            if orbit[i] % 2 == 1 and orbit[i - 1] % 2 == 0)
                    by_shape.setdefault((k, m), []).append((q, x))
    label = (f"map-side search: q odd <= {Q_MAX}, k = {K_RANGE[0]}.."
             f"{K_RANGE[-1]}, a odd < min(2^(2 lam), {A_CAP})")
    ok = report(stats, label)
    print(f"  starting points tried: {tried}")
    print(f"  cycles found, by (k, m): (q, x_min) "
          f"{ {key: val[:6] for key, val in sorted(by_shape.items())} }")
    print("ALL PASS" if ok else "FAILURES")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
