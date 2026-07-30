#!/usr/bin/env python3
"""Direct-anchor counterexample search for L595's consecutive-pd pair engine.

Unlike the author driver, this script never builds a pointwise T-orbit, depth
array, or time-index suffix array.  It jumps anchor to anchor, classifies record
anchors by a reverse scan of anchor scores, and checks each consecutive-pd pair
by exact integer cross-products.
"""

from __future__ import annotations

import argparse
from dataclasses import dataclass

from l594_common import (
    SKELETON_EXPONENTS,
    SKELETON_OFFSETS,
    first_anchor,
    jump_anchor,
    validate_hop,
    v2,
)


@dataclass(frozen=True)
class Anchor:
    time: int
    value: int
    depth: int
    mantissa: int
    gap_to_next: int | None


def terminating_anchors(seed: int, max_anchor_hops: int) -> list[Anchor]:
    x = first_anchor(seed)
    time = 0
    anchors: list[Anchor] = []
    for _ in range(max_anchor_hops):
        if x == 1:
            anchors.append(Anchor(time, 1, 1, 1, None))
            return anchors
        hop = jump_anchor(x)
        errors = validate_hop(hop)
        if errors:
            raise AssertionError((seed, time, hop, errors))
        anchors.append(
            Anchor(time, x, hop.d, hop.m, hop.g)
        )
        time += hop.d + hop.g
        x = hop.target
    raise RuntimeError(
        f"anchor-hop cap {max_anchor_hops} hit by ordinary seed {seed}"
    )


def pd_indices(anchors: list[Anchor]) -> list[int]:
    suffix_max: int | None = None
    out: list[int] = []
    for i in range(len(anchors) - 1, -1, -1):
        anchor = anchors[i]
        score = 3 * anchor.depth - 2 * anchor.time
        if suffix_max is None or score >= suffix_max:
            out.append(i)
            suffix_max = score
    out.reverse()
    return out


def check_pd_pair(
    anchors: list[Anchor], i: int, j: int
) -> tuple[list[str], dict[str, int]]:
    if not (0 <= i < j < len(anchors)):
        raise ValueError((i, j))
    source, target = anchors[i], anchors[j]
    if source.gap_to_next is None:
        raise ValueError("terminal source")
    tau = target.time - (source.time + source.depth)
    odd_steps = sum(anchor.depth for anchor in anchors[i + 1 : j])
    even_steps = tau - odd_steps
    ow = source.depth + odd_steps
    nu = tau + target.depth
    q = 3 * target.depth - 2 * tau
    h = j - i
    x_min = min(anchor.value for anchor in anchors[i + 1 : j + 1])
    carry = 2**nu * target.mantissa - 3**ow * source.mantissa

    errors: list[str] = []
    if q <= 0:
        errors.append("nonpositive_clearance")
    if q > 5 * source.depth:
        errors.append("L578a_pd_cap")
    if 3 * target.depth > 5 * source.depth + 2 * tau:
        errors.append("depth_step")
    if carry <= 0 or carry % 2 == 0:
        errors.append("pair_ledger_carry")
    if 3 * max(ow, nu) > 5 * (source.depth + tau):
        errors.append("coefficient_cap")
    if not (
        2**nu * target.mantissa > 3**ow * source.mantissa
        and 2**nu
        * target.mantissa
        * x_min**h
        <= 3**ow * source.mantissa * (x_min + 1) ** h
    ):
        errors.append("epsilon_bracket")
    data = {
        "tau": tau,
        "O": odd_steps,
        "E": even_steps,
        "Ow": ow,
        "nu": nu,
        "Q": q,
        "H": h,
        "X": x_min,
        "carry": carry,
    }
    return errors, data


def check_skeletons(max_hops: int) -> tuple[int, int]:
    seeds = [
        2**exponent - offset
        for exponent in SKELETON_EXPONENTS
        for offset in SKELETON_OFFSETS
    ]
    checked = 0
    for seed in seeds:
        x = seed
        for _ in range(max_hops):
            if x == 1:
                break
            hop = jump_anchor(x)
            errors = validate_hop(hop)
            if errors:
                raise AssertionError((seed, checked, hop, errors))
            checked += 1
            x = hop.target
    return len(seeds), checked


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--seed-max", type=int, default=3_000)
    parser.add_argument("--max-anchor-hops", type=int, default=20_000)
    parser.add_argument("--skeleton-hops", type=int, default=96)
    parser.add_argument("--bank-max", type=int, default=9)
    parser.add_argument(
        "--delta-threshold",
        type=int,
        default=528_922_733_917_028,
        help="claimed delta*(bank-max); lowering it is a negative control",
    )
    args = parser.parse_args()
    if args.seed_max < 2 or args.max_anchor_hops < 1:
        raise SystemExit("invalid bounded domain")

    skeleton_seeds, skeleton_hops = check_skeletons(args.skeleton_hops)
    print(
        "PASS  saturation_skeletons"
        f" seeds={skeleton_seeds} checked_hops={skeleton_hops}"
        " exponents=64,128,256,1024 offsets=1,3,5"
    )

    pairs = bounded_pairs = 0
    local_failures: list[object] = []
    threshold_failures: list[object] = []
    max_bounded_depth = -1
    first_bounded_pair: object | None = None
    for seed in range(1, args.seed_max, 2):
        anchors = terminating_anchors(seed, args.max_anchor_hops)
        records = pd_indices(anchors)
        for i, j in zip(records, records[1:]):
            errors, data = check_pd_pair(anchors, i, j)
            if "nonpositive_clearance" in errors:
                # The claim's pair engine is only for positive clearance.
                continue
            pairs += 1
            if errors and len(local_failures) < 20:
                local_failures.append(
                    (seed, anchors[i], anchors[j], data, errors)
                )
            source, target = anchors[i], anchors[j]
            if (
                source.mantissa <= args.bank_max
                and target.mantissa <= args.bank_max
            ):
                bounded_pairs += 1
                max_bounded_depth = max(max_bounded_depth, source.depth)
                first_bounded_pair = first_bounded_pair or (
                    seed,
                    source.time,
                    target.time,
                    source.depth,
                    source.mantissa,
                    target.mantissa,
                )
                if source.depth >= args.delta_threshold:
                    threshold_failures.append(
                        (
                            seed,
                            source.time,
                            target.time,
                            source.depth,
                            source.mantissa,
                            target.mantissa,
                        )
                    )

    local_ok = not local_failures
    threshold_ok = not threshold_failures
    print(
        f"{'PASS' if local_ok else 'FAIL'}  pd_pair_prerequisites"
        f" positive_clearance_pairs={pairs}"
        f" failures={local_failures}"
    )
    print(
        f"{'PASS' if threshold_ok else 'FAIL'}  bounded_bank_threshold"
        f" bank_max={args.bank_max} delta_threshold={args.delta_threshold}"
        f" bounded_pairs={bounded_pairs}"
        f" max_bounded_depth={max_bounded_depth}"
        f" first_bounded_pair={first_bounded_pair}"
        f" first_failure={threshold_failures[:1]}"
    )
    print(
        "coverage=finite_counterexample_search;"
        " no inference about divergent-orbit existence"
    )
    ok = local_ok and threshold_ok
    print("RESULT", "GREEN" if ok else "RED")
    return 0 if ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
