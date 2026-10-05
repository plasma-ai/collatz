#!/usr/bin/env python3
"""Exhaustive-in-offset four-field collision census, plus the three-field
coordinate round trip.  Exact stdlib integer arithmetic; every printed check
is exit-determining through the caller.

The census is exhaustive, not a scan: a shared four-field record forces
w_1 = w_2 (mod D_k) -- offset-free, since 2 is invertible -- and
|u_1 - u_2| < D_k D_{k-1}, so 2^t <= D_k D_{k-1} / |w_1 - w_2|.
"""

from __future__ import annotations

import sys
from collections import defaultdict
from math import gcd

SPINE = [(3, 2), (5, 3), (8, 5), (19, 12), (27, 17), (46, 29),
         (65, 41), (84, 53), (149, 94)]
COND = [abs(2**a - 3**k) for a, k in SPINE]

# Recorded verdicts: obstruction count per rung index 2..7.
EXPECTED = {2: 2, 3: 0, 4: 0, 5: 0, 6: 0, 7: 0}
EXPECTED_LABELS = {2: 10, 3: 48, 4: 68, 5: 174, 6: 287, 7: 424}


def q_set(k: int) -> list[int]:
    """Q_k of the zone_ii_statement coordinate."""
    qs = {1}
    qs.update(COND[i] for i in range(1, k) if COND[i] > 1)
    for i in range(1, k + 1):
        step = abs(2 ** (SPINE[i][0] - SPINE[i - 1][0])
                   - 3 ** (SPINE[i][1] - SPINE[i - 1][1]))
        if step > 1:
            qs.add(step)
    return sorted(qs)


def coord(dp: int, d: int, u: int) -> tuple[int, int, int]:
    """The three-field coordinate (y, r, lambda) of the signed anchor u."""
    y = u * pow(dp, -1, d) % d
    s, rem = divmod(dp * y - u, d)
    assert rem == 0, "the section is not integral -- convention broken"
    lam, r = divmod(s, dp)
    return y, r, lam


def uncoord(dp: int, d: int, y: int, r: int, lam: int) -> int:
    return dp * y - d * r - lam * d * dp


def v2(n: int) -> int:
    n, v = abs(n), 0
    while n % 2 == 0:
        n //= 2
        v += 1
    return v


def is_head(y: int, d: int) -> bool:
    return y % 2 == 1 and 2 * y < d


def main() -> int:
    failures: list[str] = []

    # --- item 1: the three-field coordinate ---
    cells = 0
    for k in range(2, len(SPINE) - 1):
        dp, d = COND[k - 1], COND[k]
        for q in q_set(k):
            if gcd(q, d) != 1:
                continue
            for beta in range(min(SPINE[k][1], 8)):
                for t in range(40):
                    for sigma in (1, -1):
                        u = sigma * q * 3**beta * (1 << t)
                        y, r, lam = coord(dp, d, u)
                        ok = (uncoord(dp, d, y, r, lam) == u
                              and v2(u) == t
                              and (1 if u > 0 else -1) == sigma
                              and 0 <= y < d and 0 <= r < dp)
                        if not ok:
                            failures.append(f"coordinate_cell_{k}_{q}_{beta}_{t}_{sigma}")
                        cells += 1
    if cells != 19360:
        failures.append(f"coordinate_coverage_{cells}")
    print(f"three_field_coordinate: {cells} cells, round trip exact, "
          f"t == v2(u) and sigma == sign(u) recovered: {not failures}")

    # --- items 2 and 3: the exhaustive census ---
    for k in range(2, len(SPINE) - 1):
        dp, d, dn = COND[k - 1], COND[k], COND[k + 1]
        labels = [(q, b) for q in q_set(k) if gcd(q, d) == 1
                  for b in range(SPINE[k][1])]
        if len(labels) != EXPECTED_LABELS[k]:
            failures.append(f"label_count_{k}")
        buckets: dict[int, list[tuple[int, int, int]]] = defaultdict(list)
        for q, b in labels:
            w = q * 3**b
            buckets[w % d].append((q, b, w))
        obstructions = []
        for rows in buckets.values():
            for i in range(len(rows)):
                for j in range(i + 1, len(rows)):
                    (q1, b1, w1), (q2, b2, w2) = rows[i], rows[j]
                    if w1 == w2:
                        continue                     # one anchor, two labels
                    delta, t = abs(w1 - w2), 0
                    while delta << t < d * dp:       # beyond this lambda must move
                        for sigma in (1, -1):
                            u1, u2 = sigma * (w1 << t), sigma * (w2 << t)
                            y1, _, l1 = coord(dp, d, u1)
                            y2, _, l2 = coord(dp, d, u2)
                            if (y1, l1) != (y2, l2):
                                continue
                            if gcd(u1, dn) != 1 or gcd(u2, dn) != 1:
                                continue
                            t1, t2 = coord(d, dn, u1), coord(d, dn, u2)
                            if t1[0] != t2[0] or t1[2] != t2[2]:
                                obstructions.append(
                                    ((q1, b1), (q2, b2), sigma, t, y1, l1,
                                     t1[0], t2[0], is_head(y1, d),
                                     is_head(t1[0], dn), is_head(t2[0], dn)))
                        t += 1
        head_to_head = [o for o in obstructions if o[8] and o[9] and o[10]]
        print(f"rung {SPINE[k]}: labels={len(labels)} obstructions={len(obstructions)}"
              f" head_to_head={len(head_to_head)}"
              + ("  (four-field record IS a sufficient statistic)"
                 if not obstructions else ""))
        for o in obstructions:
            print(f"    labels {o[0]}/{o[1]} sigma={o[2]:+d} t={o[3]}: "
                  f"source (y={o[4]}, lambda={o[5]}) -> targets {o[6]}, {o[7]}; "
                  f"heads: source={o[8]} targets={o[9]},{o[10]}")
        if len(obstructions) != EXPECTED[k]:
            failures.append(f"obstruction_count_{k}")
        if head_to_head:
            failures.append(f"head_to_head_{k}")

    print("collision census: recorded verdicts reproduced" if not failures
          else f"FAILURES: {failures}")
    print("DONE collision_census" if not failures else "FAILED collision_census")
    return 0 if not failures else 1


if __name__ == "__main__":
    sys.exit(main())
