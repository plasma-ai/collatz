#!/usr/bin/env python3
"""CONVERGE 2.6: independent shared-prefix DP, written from the affine state
rule in corner_budget_lemma.md, to PRICE the cycle-minimum-sound instrument.

The attack's `corner_budget` config costs 284,795 class nodes and is credited
with a 343,765 marginal.  Both figures include the pathmerge cut, which this
pass finds unsound as a cycle-minimum exclusion (it only ever fires with an
even step into y, i.e. exactly when p is off the hypothesised cycle).  This
driver re-prices with pathmerge removed, and with pathmerge kept but demoted
to a node-sharing device that may not *exclude*.

State: n = n0 + 2^k a, T^k(n) = m + 3^f a, B_k = b/3^f.
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path

FLOOR_T = 11235001691093021257301
XSTAR = 17233559145553948757361
D = XSTAR - FLOOR_T


def census(N: int, base: int, *, pathmerge: bool, coefficient: bool,
           budget: bool, mod9: bool) -> dict:
    """Exact class census; returns node count and weighted reason counts."""
    assert base % (1 << N) == 0
    domain = 1 << (N - 2)
    weighted = {"descent": 0, "pathmerge": 0, "coefficient": 0,
                "budget": 0, "mod9": 0}
    nodes = 0
    survivors = 0
    # (n0, m, k, f, b) with n = n0 + 2^k a, T^k(n) = m + 3^f a
    stack = [(3, 8, 2, 2, 0)]
    while stack:
        n0, m, k, f, b = stack.pop()
        nodes += 1
        p2 = 1 << k
        p3 = 3 ** f
        members = 1 << (N - k)
        amin = base >> k
        amax = amin + members - 1
        reason = None
        # T^k(n) - n = (m-n0) + (3^f-2^k) a, linear: max at an endpoint
        d0, d1 = (m - n0) + (p3 - p2) * amin, (m - n0) + (p3 - p2) * amax
        if max(d0, d1) < 0:
            reason = "descent"
        elif pathmerge and f > 0 and m % 3 == 2:
            r0 = (2 * m - 1) // 3
            rs = 2 * 3 ** (f - 1)
            e0, e1 = (r0 - n0) + (rs - p2) * amin, (r0 - n0) + (rs - p2) * amax
            if max(e0, e1) < 0:
                reason = "pathmerge"
        if reason is None and coefficient and p2 > p3:
            reason = "coefficient"
        if reason is None and budget and b * FLOOR_T > (D + 1) * p3:
            reason = "budget"
        if reason is None and mod9 and k == N and (base + n0) % 9 in (2, 4, 5, 8):
            reason = "mod9"
        if reason is not None:
            weighted[reason] += members
            continue
        if k == N:
            survivors += 1
            continue
        bit = 1 << k
        if m % 2 == 0:
            stack.append((n0 + bit, (3 * (m + p3) + 1) // 2, k + 1, f + 1, 3 * b))
            stack.append((n0, m // 2, k + 1, f, b + bit))
        else:
            stack.append((n0 + bit, (m + p3) // 2, k + 1, f, b + bit))
            stack.append((n0, (3 * m + 1) // 2, k + 1, f + 1, 3 * b))
    assert survivors + sum(weighted.values()) == domain, (survivors, weighted)
    return {"nodes": nodes, "survivors": survivors, "weighted": weighted}


CONFIGS = {
    "descent_only": dict(pathmerge=False, coefficient=False, budget=False, mod9=False),
    "attack_pathmerge": dict(pathmerge=True, coefficient=False, budget=False, mod9=False),
    "attack_corner_budget": dict(pathmerge=True, coefficient=True, budget=True, mod9=False),
    "attack_integrated": dict(pathmerge=True, coefficient=True, budget=True, mod9=True),
    "SOUND_budget": dict(pathmerge=False, coefficient=True, budget=True, mod9=False),
}


def aligned_corner_base(N: int) -> int:
    width = 1 << N
    low = FLOOR_T + 2
    base = ((low + width - 1) // width) * width
    assert base + 3 >= low and base + width - 1 <= XSTAR
    return base


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--N", type=int, default=25)
    ap.add_argument("--kind", default="corner", choices=("corner", "origin"))
    ap.add_argument("--out", type=Path, required=True)
    args = ap.parse_args()
    base = aligned_corner_base(args.N) if args.kind == "corner" else 0
    out = {"N": args.N, "kind": args.kind, "base": base,
           "domain": 1 << (args.N - 2), "configs": {}}
    for name, kw in CONFIGS.items():
        out["configs"][name] = census(args.N, base, **kw)
    d = out["configs"]
    # the attack's own score: cost = corner_budget nodes, marginal measured
    # against the pathmerge base
    atk_marginal = d["attack_pathmerge"]["survivors"] - d["attack_corner_budget"]["survivors"]
    atk_cost = d["attack_corner_budget"]["nodes"]
    # the sound score: pathmerge may not exclude, so the base is descent-only
    snd_marginal = d["descent_only"]["survivors"] - d["SOUND_budget"]["survivors"]
    snd_cost = d["SOUND_budget"]["nodes"]
    out["scores"] = {
        "attack_marginal": atk_marginal,
        "attack_cost_nodes": atk_cost,
        "attack_ratio": atk_cost / (3.5 * atk_marginal),
        "sound_marginal": snd_marginal,
        "sound_cost_nodes": snd_cost,
        "sound_ratio": snd_cost / (3.5 * snd_marginal),
        "sound_exact_2C_lt_7E": 2 * snd_cost < 7 * snd_marginal,
    }
    args.out.write_text(json.dumps(out, indent=2) + "\n")
    print(json.dumps(out, indent=2))


if __name__ == "__main__":
    main()
