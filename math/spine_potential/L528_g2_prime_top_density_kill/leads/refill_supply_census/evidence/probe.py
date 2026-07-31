#!/usr/bin/env python3
"""Bounded exact refill census on a long CRT-realized genuine T-prefix."""

from __future__ import annotations

import argparse
import json
import math


def T(x: int) -> int:
    return (3 * x + 1) // 2 if x & 1 else x // 2


def v2(x: int) -> int:
    if x == 0:
        raise ValueError("v2(0)")
    x = abs(x)
    return (x & -x).bit_length() - 1


def lcg(z: int) -> int:
    return (6364136223846793005 * z + 1442695040888963407) & ((1 << 64) - 1)


def make_hop_word(hops: int, seed: int):
    word: list[int] = []
    anchors: list[tuple[int, int, int]] = []
    z = seed
    for _ in range(hops):
        z = lcg(z)
        d = 1 + z % 4
        z = lcg(z)
        gap = 1 + z % 3
        anchors.append((len(word), d, gap))
        word.extend([1] * d)
        word.extend([0] * gap)
    # One last anchor lets every prescribed hop have a right endpoint.
    z = lcg(z)
    d = 1 + z % 4
    anchors.append((len(word), d, 0))
    word.extend([1] * d)
    return word, anchors


def terras_class(word: list[int]) -> int:
    """Unique residue r mod 2^N whose first N parity bits are word.

    If 2^N T^N(r) = 3^k r + c_word, integrality gives
    r = -c_word * 3^{-k} (mod 2^N).
    """
    N = len(word)
    mod = 1 << N
    c = 0
    p3 = 1
    k = 0
    for j in range(N - 1, -1, -1):
        if word[j]:
            c = (c + ((p3 << j) & (mod - 1))) & (mod - 1)
            p3 = (3 * p3) & (mod - 1)
            k += 1
    r = (-c * pow(pow(3, k, mod), -1, mod)) & (mod - 1)
    if r == 0:
        r = mod
    return r


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--hops", type=int, default=10_000)
    ap.add_argument("--schedule-seed", type=int, default=119802315326834)
    ap.add_argument("--word-step-cap", type=int, default=100_000)
    args = ap.parse_args()
    if not (10 <= args.hops <= 20_000):
        raise SystemExit("--hops must lie in [10,20000]")

    word, anchors = make_hop_word(args.hops, args.schedule_seed)
    if len(word) > args.word_step_cap:
        raise SystemExit(
            f"word length {len(word)} exceeds --word-step-cap "
            f"{args.word_step_cap}"
        )
    r = terras_class(word)

    x = r
    anchor_data = []
    next_anchor = 0
    odd_count = 0
    tame_prefixes_w4 = 0
    for i, wanted in enumerate(word):
        actual = x & 1
        if actual != wanted:
            raise AssertionError(
                f"parity mismatch at {i}: wanted {wanted}, got {actual}"
            )
        if next_anchor < len(anchors) and i == anchors[next_anchor][0]:
            _, d, gap = anchors[next_anchor]
            assert all(word[i + q] == 1 for q in range(d))
            if gap:
                assert all(word[i + d + q] == 0 for q in range(gap))
            m = (x + 1) >> d
            assert m > 0 and m & 1
            anchor_data.append(
                {
                    "clock": i,
                    "d": d,
                    "gap": gap,
                    "m": m,
                    "phi": v2(m + 1),
                }
            )
            next_anchor += 1
        if wanted:
            odd_count += 1
        # W=4 tameness: 3^O / 2^(i+1) <= 16, exact.
        if pow(3, odd_count) <= (1 << (i + 5)):
            tame_prefixes_w4 += 1
        x = T(x)

    assert next_anchor == len(anchors)
    assert len(anchor_data) == args.hops + 1

    total_refill = 0
    record_refill = 0
    record_phi = anchor_data[0]["phi"]
    refill_events = 0
    checkpoints = {}
    checkpoint_set = {
        h for h in (10, 100, 1000, args.hops) if h <= args.hops
    }
    max_phi = record_phi
    for h in range(1, args.hops + 1):
        old = anchor_data[h - 1]["phi"]
        new = anchor_data[h]["phi"]
        gain = max(0, new - old)
        total_refill += gain
        refill_events += gain > 0
        if new > record_phi:
            record_refill += new - record_phi
            record_phi = new
        max_phi = max(max_phi, new)
        if h in checkpoint_set:
            checkpoints[str(h)] = {
                "total_positive_refill": total_refill,
                "refill_events": refill_events,
                "record_only_refill": record_refill,
                "max_phi": max_phi,
                "total_over_log2_h_plus_1": total_refill
                / math.log2(h + 1),
                "total_per_hop": total_refill / h,
            }

    # The record-only notion telescopes; the proposed total-positive notion
    # demonstrably does not coincide with it.
    assert record_refill == max_phi - anchor_data[0]["phi"]
    control_fired = total_refill > 100 * max(1, record_refill)
    assert control_fired

    # Independently verify THEOREM U on every prescribed hop.
    hop_identity_failures = 0
    for i in range(args.hops):
        left = anchor_data[i]
        right = anchor_data[i + 1]
        lhs = right["m"] << (right["d"] + left["gap"])
        rhs = pow(3, left["d"]) * left["m"] + (1 << left["gap"]) - 1
        hop_identity_failures += lhs != rhs
    assert hop_identity_failures == 0

    print(
        json.dumps(
            {
                "bounds": {
                    "anchor_hops": args.hops,
                    "word_steps": len(word),
                    "word_step_cap": args.word_step_cap,
                    "schedule_seed": args.schedule_seed,
                },
                "realizer": {
                    "bits": r.bit_length(),
                    "all_parities_verified": True,
                    "all_hop_identities_verified": True,
                    "tame_prefixes_W4": tame_prefixes_w4,
                },
                "census": {
                    "initial_phi": anchor_data[0]["phi"],
                    "final_phi": anchor_data[-1]["phi"],
                    "max_phi": max_phi,
                    "total_positive_refill": total_refill,
                    "refill_events": refill_events,
                    "record_only_refill": record_refill,
                    "checkpoints": checkpoints,
                },
                "controls": {
                    "total_vs_record_refill_distinguished": control_fired,
                    "ratio_total_to_record": total_refill
                    / max(1, record_refill),
                },
                "logical_scope": (
                    "finite CRT-realized prefix; not a single infinite "
                    "divergent orbit"
                ),
            },
            indent=2,
            sort_keys=True,
        )
    )


if __name__ == "__main__":
    main()
