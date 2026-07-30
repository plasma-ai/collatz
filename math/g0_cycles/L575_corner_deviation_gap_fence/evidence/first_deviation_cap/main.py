#!/usr/bin/env python3
"""The corner first-deviation cap is 72, not 73.

In-tree inputs (cited, not re-proved):
  * L619 statement: the corner cell (K,A), T = 3^K/Delta, the certified floor
    t_0 = floor(T) = 11235001691093021257301, X* = 17233559145553948757361
    (L230's closing price); a cycle minimum at the cell lies in (T, X*].
  * L575(i): s_1 = v_2(n+1) for the min-rotation word of n's own orbit
    (unconditional orbit law).
  * L575(ii): the corner cap this leg certifies at its sharpened value.

Everything below is exact integer arithmetic.
"""
from __future__ import annotations

T0 = 11235001691093021257301          # floor(T), L619/L370(3)
XSTAR = 17233559145553948757361       # L230 closing price, L575(ii)

print(f"2^73 = {2**73}")
print(f"t_0  = {T0}")
print(f"X*   = {XSTAR}")
print(f"2^74 = {2**74}")
assert 2**73 < T0 < XSTAR < 2**74
print("PASS  the corner window is a strict sub-octave: 2^73 < t_0 < X* < 2^74")

# n ranges over the integers of the window: n > T, so n >= t_0 + 1 (T is not an
# integer -- L619 proves T is irrational-at-3 / non-integral), and n <= X*.
LO, HI = T0 + 1, XSTAR

def members_exact(v: int) -> list[int]:
    """Window integers with v_2(n+1) exactly v."""
    out = []
    u = -(-(LO + 1) // (1 << v))
    while u * (1 << v) <= HI + 1:
        if u % 2 == 1 and LO <= u * (1 << v) - 1 <= HI:
            out.append(u * (1 << v) - 1)
        u += 1
    return out

def class_size(h: int) -> int:
    """|{n in window : n = -1 mod 2^h}| by the exact floor formula."""
    return (HI + 1) // (1 << h) - (LO) // (1 << h)

print()
print("  h   |class h| (floor formula)  |class h| (enumerated)   members if <=2")
for h in range(60, 76):
    enum = sorted(m for v in range(h, 80) for m in members_exact(v))
    assert class_size(h) == len(enum), (h, class_size(h), len(enum))
    shown = enum if len(enum) <= 2 else ""
    print(f"{h:4d} {class_size(h):24d} {len(enum):22d}   {shown}")

print()
assert members_exact(73) == [] and members_exact(74) == []
print("PASS  no window integer has v_2(n+1) = 73: 2^73 < t_0+1 and 3*2^73 > X*+1")
print(f"      2^73 = {2**73} < t_0+1 = {LO}")
print(f"      3*2^73 = {3*2**73} > X*+1 = {HI+1}")
print("THEOREM (sharpening of L575(ii)):  s_1 = v_2(n+1) <= 72 for every")
print("      corner-cell cycle minimum n in (T, X*].")

pinned = members_exact(72)
assert pinned == [3 * 2**72 - 1], pinned
print(f"PASS  s_1 = 72 pins n uniquely: n = 3*2^72 - 1 = {pinned[0]}")
assert class_size(73) == 0 and class_size(72) == 1 and class_size(71) == 3
print("PASS  all-odd bar class sizes in the window: h=73 -> 0, h=72 -> 1, h=71 -> 3")

# Consequence for any word family pinned at s_1 = 73 (e.g. a 2^28-word
# saturation family with exact first deviation 73): it contains no candidate word.
print()
print("COROLLARY  a corner word family with exact first deviation 73 contains no")
print("      candidate word at all (L575(iii)'s vacuity conclusion, at the")
print("      sharpened cap): every member's rational fixed point, if it were an")
print("      integer of the window, would have v_2(n+1) = 73, which is impossible.")

# How far the tail of the class ladder is enumerable at all: sizes by depth.
print()
print("  h   |class h|      (window integers with n = -1 mod 2^h)")
for h in (40, 44, 45, 46, 48, 50, 55, 60, 65, 70, 72, 73):
    print(f"{h:4d} {class_size(h):16d}")
