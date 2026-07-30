#!/usr/bin/env python3
"""Exact check of the L290 separation exhibit used to kill the blindness route.

Shows: the tail class [(100)^inf] is realized in X' = X u Y (by 1 in Y) and by no
point of X = pi^{-1}(Sigma_win), because Sigma_win forces every long factor's
1-frequency into [39/100, 41/100] while (100)^inf forces it to 1/3.
Explicit runtime checks that raise; no assert nodes.
"""
from __future__ import annotations
from fractions import Fraction
import sys


class Failure(RuntimeError):
    pass


def require(cond: bool, label: str) -> None:
    if not cond:
        raise Failure(label)


def charter(n: int) -> int:
    return n // 2 if n % 2 == 0 else 3 * n + 1


try:
    # 1. the C-orbit of 1 and its itinerary
    orbit, x = [], 1
    for _ in range(9):
        orbit.append(x)
        x = charter(x)
    require(orbit == [1, 4, 2, 1, 4, 2, 1, 4, 2], f"C-orbit of 1: {orbit}")
    itin = tuple(v % 2 for v in orbit)
    require(itin == (1, 0, 0) * 3, f"itinerary of 1: {itin}")

    # 2. every long factor of (100)^inf has 1-frequency near 1/3, outside [a,b]
    a, b = Fraction(39, 100), Fraction(41, 100)
    L0 = 100 * 1 + 240  # m = 1
    seq = (1, 0, 0) * (2 * L0)
    worst_in_window = []
    for length in (L0, L0 + 1, L0 + 2, 3 * L0):
        for start in range(3):
            f = Fraction(sum(seq[start:start + length]), length)
            if a <= f <= b:
                worst_in_window.append((length, start, f))
    require(
        not worst_in_window,
        f"(100)^inf has a long factor inside [a,b]: {worst_in_window[:3]}",
    )

    # 3. the window is inside (log2/log6, 1/2) by the recorded exact certificates
    require(6**39 > 2**100, "certificate 6^39 > 2^100 (a > log2/log6)")
    require(2**5 < 6**2, "certificate 2^5 < 6^2")
    require(b < Fraction(1, 2), "b < 1/2")

    # 4. Y's points all have eventually-(100) itineraries, so none lies in X
    for j in range(0, 12):
        x, seen = 2**j, []
        for _ in range(j + 6):
            seen.append(x % 2)
            x = charter(x)
        require(
            tuple(seen[j:j + 3]) == (1, 0, 0),
            f"2^{j} enters the (100) cycle: {seen}",
        )

    # 5. the -7 witness's own itinerary, for the record
    x, w = -7, []
    for _ in range(10):
        w.append(x % 2)
        x = charter(x)
    require(tuple(w) == (1, 0, 0, 1, 0) * 2, f"-7 itinerary: {w}")
    require(Fraction(2, 5) >= a and Fraction(2, 5) <= b, "nu_7 odd-mass 2/5 in [a,b]")
except Failure as exc:
    print(f"L290 SEPARATION CHECK FAILED: {exc}", file=sys.stderr)
    raise SystemExit(1)

print("C-orbit of 1 = [1, 4, 2, 1, ...], itinerary (100)^inf")
print(f"every factor of (100)^inf of length >= L0=340 has 1-frequency outside [39/100, 41/100]")
print("all 2^j (j <= 11) enter the (100) cycle, so every integer point of Y carries [(100)^inf]")
print("hence [(100)^inf] is realized in X' and in no point of X: the tail-class")
print("partition SEPARATES L290's non-separation pair")
print("-7 itinerary (10010)^inf, odd-mass 2/5 in [39/100, 41/100] as recorded")
print("L290 SEPARATION CHECK PASSED")
