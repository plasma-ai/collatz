#!/usr/bin/env python3
"""Verify the explicit read-supply cap inequality at every near-critical rung.

Standalone: the closed form is re-implemented here so the check does not depend
on the other script's module-level work.
"""
import sys
from fractions import Fraction

V = 6
CAP = Fraction(1, 1 << (2 * V + 1))


def odd_count(lo, hi):
    return 0 if hi < lo else (hi + 1) // 2 - lo // 2


def read_supply(A, D):
    Bmax = D >> V
    if Bmax == 0:
        return 0
    total = 0
    for h in range(V, A):
        L = 1 << (A - h)
        q0, r0 = divmod(L - 1, D)
        if q0 < 2:
            if q0 + 1 < 2:
                if L < D:
                    break
                continue
        split = D - 1 - r0
        total += (odd_count(1, min(split, Bmax)) * (q0 // 2)
                  + odd_count(max(1, split + 1), Bmax) * ((q0 + 1) // 2))
    return total


bad, rows = [], []
for K in range(1, 3001):
    p = 3**K
    a0 = p.bit_length() - 1
    for A in (a0, a0 + 1):
        D = abs((1 << A) - p)
        if D < 3 or D % 2 == 0 or 127 * D >= (1 << A):
            continue
        N = read_supply(A, D)
        dens = Fraction(N, 1 << A)
        M = Fraction(1 << A, D)
        bound = (CAP + Fraction(1, (1 << (V + 1)) * D)
                 + Fraction(int(M).bit_length(), 1 << (2 * V + 2)) / M)
        rows.append((A, K, float(M), float(dens), float(bound)))
        if not dens < bound:
            bad.append(("BOUND", A, K, float(dens), float(bound)))
        if dens > CAP:
            bad.append(("OVER-CAP", A, K, float(dens)))

print(f"near-critical rungs tested (K <= 3000): {len(rows)}")
print(f"violations of  density < 2^-13 + 2^-(v+1)/D + (bitlen M)/(2^14 M): "
      f"{[b for b in bad if b[0] == 'BOUND']}")
print(f"violations of  density <= 2^-13: "
      f"{[b for b in bad if b[0] == 'OVER-CAP']}")
mx = max(rows, key=lambda r: r[3])
print(f"max density {mx[3]:.6e} at rung ({mx[0]},{mx[1]}), margin {mx[2]:.1f} "
      f"= {mx[3] / float(CAP):.4f} x 2^-13")
mn = min(rows, key=lambda r: r[3])
print(f"min density {mn[3]:.6e} at rung ({mn[0]},{mn[1]}), margin {mn[2]:.1f} "
      f"= {mn[3] / float(CAP):.4f} x 2^-13")
print("VERDICT: PASS" if not bad else "VERDICT: FAIL")
sys.exit(0 if not bad else 1)
