#!/usr/bin/env python3
"""Independent exact audit of anchor_transport_inventory.

This leg works label-pair first (rather than the author's record buckets) and
generates budget-reachable offsets forward from each label (rather than
minimising a lift backwards from each target offset).  All arithmetic deciding
the verdict is integer arithmetic.  ``--tamper`` deliberately changes one
expected count and must make the leg fail.
"""

from __future__ import annotations

import argparse
import itertools
import sys
from math import gcd


SPINE = [(3, 2), (5, 3), (8, 5), (19, 12), (27, 17), (46, 29),
         (65, 41), (84, 53), (149, 94)]
COND = [abs((1 << a) - 3**k) for a, k in SPINE]
EXPECTED_LABELS = [10, 48, 68, 174, 287, 424]
EXPECTED_CONGRUENT = [4, 0, 0, 0, 0, 0]
EXPECTED_COLLISIONS = [2, 0, 0, 0, 0, 0]
EXPECTED_REACH = {
    0: 176,
    1: 211,
    255: 386,
    (1 << 32) - 1: 962,
    (1 << 64) - 1: 1582,
    (1 << 128) - 1: 1705,
}


def q_set(k: int) -> tuple[int, ...]:
    out = {1}
    out.update(COND[i] for i in range(1, k) if COND[i] > 1)
    for i in range(1, k + 1):
        da = SPINE[i][0] - SPINE[i - 1][0]
        dk = SPINE[i][1] - SPINE[i - 1][1]
        q = abs((1 << da) - 3**dk)
        if q > 1:
            out.add(q)
    return tuple(sorted(out))


def coord(k: int, u: int) -> tuple[int, int, int]:
    dp, d = COND[k - 1], COND[k]
    y = (u * pow(dp, -1, d)) % d
    numerator = dp * y - u
    assert numerator % d == 0
    lam, r = divmod(numerator // d, dp)
    return y, r, lam


def labels(k: int) -> list[tuple[int, int, int]]:
    d = COND[k]
    return [(q, beta, q * 3**beta) for q in q_set(k) if gcd(q, d) == 1
            for beta in range(SPINE[k][1])]


def representations(k: int, u: int) -> list[tuple[int, int]]:
    a = abs(u)
    return [(q, beta) for q, beta, w in labels(k) if w == a]


def round_trip_and_lift() -> int:
    checked = 0
    # Boundary values plus a deterministic LCG, reduced only by coprimality.
    state = 0x5EEDC0DE
    for k in range(2, 8):
        dp, d = COND[k - 1], COND[k]
        samples = [1, -1, d - 1, 1 - d, d + 1, -d - 1,
                   d * dp - 1, 1 - d * dp]
        for _ in range(256):
            state = (1103515245 * state + 12345) % (1 << 63)
            a = 1 + state % (4 * d * dp + 1)
            samples.extend((a, -a))
        for u in samples:
            if gcd(u, d) != 1:
                continue
            y, r, lam = coord(k, u)
            rebuilt = dp * y - d * r - lam * d * dp
            assert rebuilt == u
            assert 0 <= r < dp and 0 < y < d
            assert abs(lam) <= (abs(u) + d * dp - 1) // (d * dp)
            checked += 1
    return checked


def pair_first_census(k: int) -> tuple[int, int, int]:
    rows = labels(k)
    dp, d, dn = COND[k - 1], COND[k], COND[k + 1]
    congruent = 0
    collisions: list[tuple[int, int, int, int]] = []
    for (_, _, w1), (_, _, w2) in itertools.combinations(rows, 2):
        if w1 == w2 or (w1 - w2) % d:
            continue
        congruent += 1
        delta = abs(w1 - w2)
        # The strict collision bound makes this loop exhaustive.
        t = 0
        while delta * (1 << t) < d * dp:
            for sigma in (1, -1):
                u1, u2 = sigma * w1 * (1 << t), sigma * w2 * (1 << t)
                y1, _, l1 = coord(k, u1)
                y2, _, l2 = coord(k, u2)
                if (y1, l1) != (y2, l2):
                    continue
                if gcd(u1, dn) != 1 or gcd(u2, dn) != 1:
                    continue
                ty1, _, tl1 = coord(k + 1, u1)
                ty2, _, tl2 = coord(k + 1, u2)
                if (ty1, tl1) != (ty2, tl2):
                    collisions.append((w1, w2, sigma, t))
            t += 1
    return len(rows), congruent, len(collisions)


def iff_counterexample() -> str:
    # Source K=5 excludes beta=5; target K=12 includes it.  This tests the
    # page's licensed-label convention, not merely the ambient Z-coordinate.
    u, source, target, budget = 3**5, 2, 3, 4
    assert representations(source, u) == []
    assert representations(target, u) == [(1, 5)]
    assert gcd(u, COND[source]) == gcd(u, COND[target]) == 1
    sy, sr, slam = coord(source, u)
    ty, tr, tlam = coord(target, u)
    transferred = ((budget + 1) * COND[source - 1] + COND[target] - 1) // COND[target]
    assert abs(slam) <= budget and abs(tlam) <= transferred
    return (f"u={u}: source reps={representations(source, u)}, "
            f"source coord={(sy, sr, slam)}, target reps={representations(target, u)}, "
            f"target coord={(ty, tr, tlam)}, B={budget}, target bound={transferred}")


def forward_budget_reach() -> tuple[dict[int, int], int, int, dict[int, int]]:
    k = 3
    dp, d = COND[k - 1], COND[k]
    inv = pow(dp, -1, d)
    orbit: dict[int, int] = {}
    x = inv
    while x not in orbit:
        orbit[x] = len(orbit)
        x = 2 * x % d
    period = len(orbit)
    signed: list[tuple[int, int]] = []
    for _, _, w0 in labels(k):
        for sign in (1, -1):
            w = sign * w0
            y = w * inv % d
            if y in orbit:
                signed.append((w, orbit[y]))
    assert len(signed) == 36 and period == 1705

    reached = {b: set() for b in EXPECTED_REACH}
    witness_offsets = {261, 1690, 779, 973}
    witness_min: dict[int, int] = {o: 1 << 10000 for o in witness_offsets}
    for w, off in signed:
        u = w
        for m in range(period):
            target = (off + m) % period
            lam = coord(k, u)[2]
            for b in reached:
                if abs(lam) <= b:
                    reached[b].add(target)
            if target in witness_min:
                witness_min[target] = min(witness_min[target], abs(lam))
            u *= 2

    rho = (d * dp - 1).bit_length()
    lattice = {off for _, off in signed}
    cyclic = set()
    forward = set()
    for off in lattice:
        for j in range(rho + 1):
            forward.add((off + j) % period)
            cyclic.add((off + j) % period)
            cyclic.add((off - j) % period)
    return ({b: len(v) for b, v in reached.items()}, len(cyclic), len(forward),
            witness_min)


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--tamper", action="store_true")
    args = ap.parse_args()
    failures: list[str] = []

    cells = round_trip_and_lift()
    print(f"ROUNDTRIP exact cells={cells}")
    for pos, k in enumerate(range(2, 8)):
        got = pair_first_census(k)
        expected_collision = EXPECTED_COLLISIONS[pos] + (1 if args.tamper and k == 2 else 0)
        want = (EXPECTED_LABELS[pos], EXPECTED_CONGRUENT[pos], expected_collision)
        print(f"PAIR_CENSUS rung={SPINE[k]} got={got} expected={want}")
        if got != want:
            failures.append(f"pair census {SPINE[k]}")

    witness = iff_counterexample()
    print("IFF_COUNTEREXAMPLE " + witness)

    reach, zone_i, forward, mins = forward_budget_reach()
    print(f"FORWARD_REACH {reach}")
    print(f"ZONE_COUNTS cyclic={zone_i} forward={forward}")
    print("WITNESS_BITS " + repr({o: v.bit_length() for o, v in sorted(mins.items())}))
    if reach != EXPECTED_REACH:
        failures.append("forward reach")
    if (zone_i, forward) != (957, 549):
        failures.append("zone counts")
    if {o: v.bit_length() for o, v in mins.items()} != {261: 21, 1690: 29, 779: 53, 973: 22}:
        failures.append("witness lifts")

    if failures:
        print("RESULT RED: " + "; ".join(failures))
        return 1
    print("RESULT GREEN: arithmetic reproduced; licensed-record iff is FALSE by witness")
    return 0


if __name__ == "__main__":
    sys.exit(main())
