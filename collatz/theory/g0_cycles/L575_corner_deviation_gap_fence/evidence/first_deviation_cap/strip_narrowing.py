#!/usr/bin/env python3
"""What an s_1 cap buys on L575's candidate strip.

L575(ii) records the corner strip: candidate words have (s_1, s_2) in
[1,74] x [2,190], and [1,26] x [2,114] when the base must be live.  The m = 1
necessary inequality of L575(iii) is

    2^(s_2 + 1) < 3^(s_1) (X* + 2) + 2^(s_1 + 1),

so a cap on s_1 propagates to a cap on s_2.  This script computes the exact
implied s_2 ceiling for each candidate s_1 cap, in exact integer arithmetic.
"""
from __future__ import annotations

XSTAR = 17233559145553948757361


def s2_cap(s1: int) -> int:
    """Largest s_2 satisfying L575(iii)'s m = 1 inequality at this s_1."""
    rhs = 3**s1 * (XSTAR + 2) + 2 ** (s1 + 1)
    s2 = s1 + 1
    while 2 ** (s2 + 1 + 1) < rhs:      # test s_2 + 1
        s2 += 1
    return s2


print(" s_1 cap    implied s_2 ceiling   (L575 files 190 at s_1 <= 74)")
for cap in (74, 73, 72, 71, 60, 50, 45, 44, 43, 40, 35, 30, 26):
    print(f"{cap:8d} {max(s2_cap(t) for t in range(1, cap + 1)):18d}")

print()
print("per-level detail near the filed and new caps:")
for t in (26, 40, 43, 44, 71, 72, 73, 74):
    print(f"   s_1 = {t:3d} -> s_2 <= {s2_cap(t)}")
