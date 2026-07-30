#!/usr/bin/env python3
"""Structurally disjoint reproduction of L594's full-corpus census.

The author walks every T-orbit one point at a time, stores it, and discovers
anchors by scanning depth arrays.  This verifier instead uses the closed-form
anchor jump in l594_common.py and never constructs a pointwise orbit or suffix
array.  Exact integer comparisons decide every verdict.
"""

from __future__ import annotations

import argparse
import json
from collections import Counter
from math import gcd

from l594_common import anchor_hops, skeleton_suite, validate_hop


EXPECTED = {
    "anchor_hops": 1_888_645,
    "generalized_exits": 1_354_874,
    "exit_class:g_ge_2_only": 790_842,
    "exit_class:joint": 197_827,
    "exit_class:bank_increase_g1": 366_205,
}


def corpus_seeds(seed_max: int) -> list[int]:
    """Independently spell the pinned probe's union of input domains."""
    closure = set(range(1, seed_max))
    cofactor = set(range(1, min(seed_max, 8_000)))
    flat = set(range(1, min(seed_max, 40_000), 2))
    fixed = {
        27,
        703,
        26_623,
        908_577_341,
        670_617_279,
        2**20 - 1,
        2**20 - 3,
        2**20 - 5,
        2**24 - 3,
        2**24 - 5,
        2**31 - 1,
        2**61 - 1,
        2**89 - 1,
        2**101 - 1,
        2**127 - 1,
        46_856_990_301_342_269,
    }
    saturation = {
        2**n - off
        for n in range(2, 201)
        for off in (1, 3, 5)
        if 2**n - off >= 1 and (2**n - off) % 2 == 1
    }
    return sorted(closure | cofactor | flat | fixed | saturation)


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--seed-max", type=int, default=100_000)
    parser.add_argument(
        "--expect-anchor-hops",
        type=int,
        default=EXPECTED["anchor_hops"],
        help="negative-control input: changing this must make the leg red",
    )
    args = parser.parse_args()

    skeleton_seeds, skeleton_hops = skeleton_suite()
    print(
        "PASS  saturation_skeletons"
        f" seeds={skeleton_seeds} checked_hops={skeleton_hops}"
        " exponents=64,128,256,1024 offsets=1,3,5"
    )

    counts: Counter[str] = Counter()
    failures: list[object] = []
    seeds = corpus_seeds(args.seed_max)
    for seed in seeds:
        try:
            hops = anchor_hops(
                seed, max_hops=500_000, require_termination=True
            )
            for index, hop in enumerate(hops):
                counts["anchor_hops"] += 1
                errors = validate_hop(hop)
                if errors and len(failures) < 20:
                    failures.append((seed, index, hop, errors))
                carry = 2**hop.g - 1
                common = gcd(hop.m, hop.mp)
                if common > 1 and (2**hop.g + 1) % common:
                    counts["wrong_divisor_plus"] += 1
                in_regime = hop.g == 1 and hop.mp <= hop.m
                if in_regime:
                    continue
                counts["generalized_exits"] += 1
                cofactor_exit = hop.g >= 2
                bank_up = hop.mp > hop.m
                if cofactor_exit and bank_up:
                    label = "joint"
                elif cofactor_exit:
                    label = "g_ge_2_only"
                elif bank_up:
                    label = "bank_increase_g1"
                else:
                    failures.append(("classification", seed, index, hop))
                    label = "unclassified"
                counts[f"exit_class:{label}"] += 1
        except RuntimeError as exc:
            failures.append(str(exc))

    expected = dict(EXPECTED)
    expected["anchor_hops"] = args.expect_anchor_hops
    comparisons: dict[str, bool] = {}
    for key, want in expected.items():
        got = counts[key]
        comparisons[key] = got == want
        print(
            f"{'PASS' if got == want else 'FAIL'}  {key}"
            f" got={got} expected={want}"
        )
    mutation_fires = counts["wrong_divisor_plus"] > 0
    print(
        f"{'PASS' if mutation_fires else 'FAIL'}  wrong_divisor_plus_fires"
        f" got={counts['wrong_divisor_plus']} expected=>0"
    )
    no_failures = not failures
    print(
        f"{'PASS' if no_failures else 'FAIL'}  identity_and_cofactor"
        f" failures={json.dumps(failures, default=str)}"
    )
    print(f"work: seeds={len(seeds)}")
    ok = all(comparisons.values()) and mutation_fires and no_failures
    print("RESULT", "GREEN" if ok else "RED")
    return 0 if ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
