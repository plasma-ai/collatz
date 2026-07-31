#!/usr/bin/env python3
"""What a lift budget reaches: exact sweep at the base transport rung, and the
reach bound's scaling across the recorded rungs.

Exact stdlib integer arithmetic; every check exit-determining through main.py.

Closed form:  lambda = floor((D_prev*y - u)/(D*D_prev)), so |lambda| <= B iff
w*2^m <= D_prev*y + B*D*D_prev, whence m <= rho_k + log2(B+1) per label -- a
ONE-SIDED collar.  Reach <= |Lambda| * (rho_k + ceil(log2(B+1)) + 1).
"""

from __future__ import annotations

import sys
from math import gcd


def ceil_log2(n: int) -> int:
    """Exact ceil(log2(n)) for n >= 1, by bit length -- no floating log
    participates in any committed value (fleet precision convention)."""
    return (n - 1).bit_length()

SPINE = [(3, 2), (5, 3), (8, 5), (19, 12), (27, 17), (46, 29),
         (65, 41), (84, 53), (149, 94)]
COND = [abs(2**a - 3**k) for a, k in SPINE]
ORD2 = {3: 1705, 4: 1001140, 5: 36215055468, 6: 3433941554912820,
        7: 1146192361748037144810}          # ord_{D_k}(2), as zone_ii_statement records
ZONE_II = {25: 261, 47: 1690, 73: 779, 75: 973}       # base-rung witnesses, from the lead
EXPECTED_REACH = {0: 176, 1: 211, 255: 386, 2**32 - 1: 962,
                  2**64 - 1: 1582, 2**128 - 1: 1705}
EXPECTED_LIFT_BITS = {25: 21, 47: 29, 73: 53, 75: 22}
EXPECTED_ZONE_I, EXPECTED_FORWARD = 957, 549


def q_set(k: int) -> list[int]:
    qs = {1}
    qs.update(COND[i] for i in range(1, k) if COND[i] > 1)
    for i in range(1, k + 1):
        step = abs(2 ** (SPINE[i][0] - SPINE[i - 1][0])
                   - 3 ** (SPINE[i][1] - SPINE[i - 1][1]))
        if step > 1:
            qs.add(step)
    return sorted(qs)


def main() -> int:
    failures: list[str] = []
    d, dp, kk = COND[3], COND[2], SPINE[3][1]              # rung (19,12)
    inv = pow(dp, -1, d)
    orbit, x = {}, inv % d
    while x not in orbit:
        orbit[x] = len(orbit)
        x = 2 * x % d
    period = len(orbit)
    rho = ceil_log2(d * dp)
    print(f"rung {SPINE[3]}: D={d} D_prev={dp} origin={inv} period={period} rho={rho}")

    labels = []
    for q in q_set(3):
        for g in range(kk):
            for eta in (1, -1):
                w = eta * q * 3**g
                y = w * inv % d
                if gcd(abs(w), d) == 1 and y in orbit:
                    labels.append((w, orbit[y]))
    lattice = sorted({off for _, off in labels})
    print(f"licensed labels in the plus hover coset: {len(labels)}; "
          f"lattice offsets: {len(lattice)}")
    if len(labels) != 36 or len(lattice) != 36:
        failures.append("label_coverage")

    def lift(w: int, m: int) -> int:
        u = w * (1 << m)
        return (dp * (u * inv % d) - u) // (d * dp)

    best = []
    for t in range(period):
        bl = min(abs(lift(w, (t - off) % period)) for w, off in labels)
        best.append(bl)

    for b, expected in EXPECTED_REACH.items():
        reach = sum(1 for v in best if v <= b)
        print(f"budget B={b}: reaches {reach} of {period} offsets "
              f"({100*reach/period:.1f}%)")
        if reach != expected:
            failures.append(f"reach_{b}")

    zone_i = sum(1 for t in range(period)
                 if min(min((t - o) % period, (o - t) % period) for o in lattice) <= rho)
    forward = sum(1 for t in range(period)
                  if min((t - o) % period for o in lattice) <= rho)
    print(f"Zone I (cyclic rho-neighbourhood) = {zone_i}; forward-only collar = "
          f"{forward}; budget-0 reach = {sum(1 for v in best if v == 0)}")
    if (zone_i, forward) != (EXPECTED_ZONE_I, EXPECTED_FORWARD):
        failures.append("zone_fences")

    print("Zone-II witnesses of the lead, minimal lift over every licensed label:")
    for val, off in sorted(ZONE_II.items()):
        resid = pow(2, off, d) * inv % d
        bits = best[off].bit_length()
        print(f"  {val}@{off}: coset element {resid} (matches: {resid == val}), "
              f"minimal |lambda| = {best[off]} ({bits} bits)")
        if resid != val or bits != EXPECTED_LIFT_BITS[val]:
            failures.append(f"witness_{val}")

    print("reach bound and its scaling (bound = |Lambda|*(rho+ceil(log2(B+1))+1)):")
    for k in range(3, 8):
        dk, dpk, kkk = COND[k], COND[k - 1], SPINE[k][1]
        lam = 2 * len([q for q in q_set(k) if gcd(q, dk) == 1]) * kkk
        rk = ceil_log2(dk * dpk)
        pk = ORD2[k]
        bound = lam * (rk + 1)
        need = pk / lam - rk
        tag = "bound vacuous" if bound >= pk else f"<= {100*bound/pk:.4f}% of P"
        print(f"  rung {SPINE[k]}: |Lambda|<={lam} rho={rk} P={pk} "
              f"reach(B=0) {tag}; log2 B for constant coverage >~ {need:.3g}")
        if k > 3 and bound >= pk:
            failures.append(f"scaling_{k}")

    print("budget reach reproduced" if not failures else f"FAILURES: {failures}")
    print("DONE budget_reach" if not failures else "FAILED budget_reach")
    return 0 if not failures else 1


if __name__ == "__main__":
    sys.exit(main())
