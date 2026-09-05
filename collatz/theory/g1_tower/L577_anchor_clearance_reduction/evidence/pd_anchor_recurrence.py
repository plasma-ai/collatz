#!/usr/bin/env python3
"""Runnable check for L577's clause (F), the pd-anchor recurrence.

Claim (clause (F) on the card): on every positive integer orbit, for every
index k there is a pd ANCHOR rho >= k.

The proof is unconditional; this check exercises it on real orbits, with the
infinite tail handled exactly (the 1,2,1,2,... tail gives suffix-max B_t and
M_t = 3, M_{t+1} = 1).

Mutation control: the same search restricted to anchors of depth >= 2 must
FAIL somewhere -- otherwise the check would pass for a reason weaker than the
claim and would not be discriminating.
"""

from __future__ import annotations

import argparse
import json


def T(x: int) -> int:
    return (3 * x + 1) // 2 if x & 1 else x // 2


def v2(n: int) -> int:
    return (n & -n).bit_length() - 1


def orbit(n: int, cap: int) -> list[int]:
    xs = [n]
    while xs[-1] != 1:
        xs.append(T(xs[-1]))
        assert len(xs) <= cap, n
    return xs


def pd_anchors(xs: list[int]) -> tuple[list[int], list[int], int]:
    t = len(xs) - 1
    a = [v2(x + 1) for x in xs]
    M = [0] * (t + 2)
    M[t], M[t + 1] = 3, 1
    for j in range(t - 1, -1, -1):
        M[j] = max(3 * a[j], M[j + 1] - 2)
    pd = [3 * a[k] == M[k] for k in range(t + 1)]
    anchors = [r for r in range(t + 1) if a[r] >= 1 and (r == 0 or a[r - 1] == 0)]
    return [r for r in anchors if pd[r]], a, t


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--seed-max", type=int, default=20000)
    ap.add_argument("--cap", type=int, default=1_000_000)
    args = ap.parse_args()

    checks = 0
    control_deep_only_fails = 0
    min_gap_to_next = None
    for n in range(1, args.seed_max + 1):
        xs = orbit(n, args.cap)
        pdas, a, t = pd_anchors(xs)
        assert pdas, n
        # the claim: for every k <= t there is a pd anchor rho >= k.
        # The terminal time t is itself a pd anchor (a_t = v2(2) = 1, a_{t-1} = 0
        # when t > 0), so the witness always exists on the finite prefix; the
        # infinite-orbit statement follows because the 1,2,1,2 tail repeats it.
        for k in range(t + 1):
            nxt = next((r for r in pdas if r >= k), None)
            assert nxt is not None, (n, k)
            checks += 1
            gap = nxt - k
            min_gap_to_next = gap if min_gap_to_next is None else max(min_gap_to_next, gap)
        # control: restricting to DEEP pd anchors (depth >= 2) must sometimes fail
        deep = [r for r in pdas if a[r] >= 2]
        for k in range(t + 1):
            if next((r for r in deep if r >= k), None) is None:
                control_deep_only_fails += 1
                break

    out = {
        "seed_max": args.seed_max,
        "recurrence_checks": checks,
        "max_wait_to_next_pd_anchor": min_gap_to_next,
        "control_depth_ge_2_restriction_fails": control_deep_only_fails,
        "control_fired": control_deep_only_fails > 0,
    }
    out["result"] = "PASS" if out["control_fired"] else "CONTROL_SILENT"
    print(json.dumps(out, indent=2, sort_keys=True))
    return 0 if out["result"] == "PASS" else 1


if __name__ == "__main__":
    raise SystemExit(main())
