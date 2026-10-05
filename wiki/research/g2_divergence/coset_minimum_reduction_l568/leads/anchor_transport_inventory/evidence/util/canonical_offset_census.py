#!/usr/bin/env python3
"""Canonical-offset (reading C) census: with the offset field a function of y,
the record is effectively (y, lambda, sigma) and collisions recur past the base
rung.  Exact stdlib integer arithmetic.

The cap is disclosed, not hidden: anchors below 2^CAP_BITS only.  At rungs
whose conductor exceeds the cap the census is VACUOUS by construction (all
anchors then lie in distinct residues), and the driver says so rather than
printing a zero that reads as a decision.
"""

from __future__ import annotations

import sys
from collections import defaultdict
from math import gcd

SPINE = [(3, 2), (5, 3), (8, 5), (19, 12), (27, 17), (46, 29),
         (65, 41), (84, 53), (149, 94)]
COND = [abs(2**a - 3**k) for a, k in SPINE]
CAP_BITS = 40
EXPECTED = {2: 19, 3: 16, 4: 114}          # decided rungs
VACUOUS = {5, 6, 7}                        # conductor above the cap


def q_set(k: int) -> list[int]:
    qs = {1}
    qs.update(COND[i] for i in range(1, k) if COND[i] > 1)
    for i in range(1, k + 1):
        step = abs(2 ** (SPINE[i][0] - SPINE[i - 1][0])
                   - 3 ** (SPINE[i][1] - SPINE[i - 1][1]))
        if step > 1:
            qs.add(step)
    return sorted(qs)


def coord(dp: int, d: int, u: int) -> tuple[int, int, int]:
    y = u * pow(dp, -1, d) % d
    s, rem = divmod(dp * y - u, d)
    assert rem == 0
    lam, r = divmod(s, dp)
    return y, r, lam


def main() -> int:
    failures: list[str] = []
    cap = 1 << CAP_BITS
    for k in range(2, len(SPINE) - 1):
        dp, d, dn = COND[k - 1], COND[k], COND[k + 1]
        if k in VACUOUS:
            vacuous = d > cap
            print(f"rung {SPINE[k]}: conductor {d} exceeds the 2^{CAP_BITS} cap -- "
                  f"census VACUOUS, nothing decided here: {vacuous}")
            if not vacuous:
                failures.append(f"vacuity_claim_{k}")
            continue
        buckets: dict[tuple[int, int, int], list[int]] = defaultdict(list)
        for q in q_set(k):
            if gcd(q, d) != 1:
                continue
            for beta in range(SPINE[k][1]):
                w = q * 3**beta
                for t in range(CAP_BITS + 1):
                    u = w << t
                    if u >= cap:
                        break
                    for sigma in (1, -1):
                        su = sigma * u
                        y, _, lam = coord(dp, d, su)
                        buckets[(y, lam, sigma)].append(su)
        obstructions = []
        for key, us in buckets.items():
            distinct = sorted(set(us))
            if len(distinct) < 2:
                continue
            targets = {u: coord(d, dn, u)[0] for u in distinct if gcd(u, dn) == 1}
            if len(set(targets.values())) > 1:
                obstructions.append((key, distinct[:3], sorted(set(targets.values()))[:3]))
        print(f"rung {SPINE[k]}: reading-C obstructions={len(obstructions)} "
              f"(anchors below 2^{CAP_BITS})")
        for key, us, ys in obstructions[:2]:
            print(f"    record (y={key[0]}, lambda={key[1]}, sigma={key[2]:+d}) "
                  f"shared by anchors {us} -> distinct targets {ys}")
        if len(obstructions) != EXPECTED[k]:
            failures.append(f"reading_c_count_{k}")

    print("canonical-offset census: recorded verdicts reproduced" if not failures
          else f"FAILURES: {failures}")
    print("DONE canonical_offset_census" if not failures
          else "FAILED canonical_offset_census")
    return 0 if not failures else 1


if __name__ == "__main__":
    sys.exit(main())
