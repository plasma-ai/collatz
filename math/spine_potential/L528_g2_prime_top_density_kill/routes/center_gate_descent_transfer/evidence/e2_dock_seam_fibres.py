#!/usr/bin/env python3
"""Per-seam fibre census for the S1 replacement-dock candidate."""

from __future__ import annotations

import argparse
import json
import random
import time
from collections import Counter, defaultdict
from fractions import Fraction
from pathlib import Path


MOD = 7153
SHUFFLE_SEED = 0xD0C5235


def v2(n: int) -> int:
    return (n & -n).bit_length() - 1


def step(x: int) -> int:
    return (3 * x + 1) // 2 if x & 1 else x // 2


def shuffled_carry(word: list[int], seed: int, n: int, x_n: int) -> int:
    shuffled = list(word)
    mix = (
        SHUFFLE_SEED
        ^ (seed * 0x9E3779B185EBCA87)
        ^ (n * 0xC2B2AE3D27D4EB4F)
        ^ (x_n & ((1 << 64) - 1))
    ) & ((1 << 128) - 1)
    random.Random(mix).shuffle(shuffled)
    carry = 0
    for j, bit in enumerate(shuffled):
        if bit:
            carry = (3 * carry + pow(2, j, MOD)) % MOD
    return carry


def tv(left: Counter[int], right: Counter[int]) -> Fraction:
    n = sum(left.values())
    if n != sum(right.values()) or n == 0:
        raise AssertionError("unequal or empty fibre")
    return Fraction(
        sum(abs(left[k] - right[k]) for k in set(left) | set(right)),
        2 * n,
    )


def fj(x: Fraction) -> dict[str, int]:
    return {"numerator": x.numerator, "denominator": x.denominator}


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--output", type=Path, required=True)
    ap.add_argument("--seed-limit", type=int, default=1 << 18)
    ap.add_argument("--path-cap", type=int, default=10_000)
    ap.add_argument("--event-cap", type=int, default=2_000_000)
    ap.add_argument("--deadline-seconds", type=int, default=900)
    args = ap.parse_args()
    if (
        args.seed_limit,
        args.path_cap,
        args.event_cap,
    ) != (1 << 18, 10_000, 2_000_000):
        ap.error("registered fibre domain mismatch")

    deadline = time.monotonic() + args.deadline_seconds
    seen_by_n = {n: set() for n in range(64, 129)}
    genuine: dict[int, Counter[int]] = defaultdict(Counter)
    shuffled: dict[int, Counter[int]] = defaultdict(Counter)
    events = 0
    seeds_completed = 0
    stop_reason = None

    for seed in range(1, args.seed_limit, 2):
        if time.monotonic() > deadline:
            stop_reason = f"deadline before seed {seed}"
            break
        states = [seed]
        while states[-1] not in (1, 2):
            if len(states) > args.path_cap:
                stop_reason = f"path cap at seed {seed}"
                break
            states.append(step(states[-1]))
        if stop_reason:
            break
        entry = len(states) - 1
        words = [x & 1 for x in states[:-1]]
        ones_prefix = [0]
        carries = [0]
        for j, bit in enumerate(words):
            ones_prefix.append(ones_prefix[-1] + bit)
            carries.append(
                (
                    3 * carries[-1] + pow(2, j, MOD)
                    if bit
                    else carries[-1]
                )
                % MOD
            )
        terminal = 3 if states[-1] == 1 else 1
        d3 = [0] * len(states)
        d3[-1] = terminal
        for j in range(entry - 1, -1, -1):
            d3[j] = max(3 * v2(states[j] + 1), d3[j + 1] - 2)
        good = [
            d3[j] == 3 * v2(states[j] + 1)
            and v2(states[j] + 1) <= 2
            for j in range(entry)
        ]
        gp = [0]
        for flag in good:
            gp.append(gp[-1] + int(flag))
        for n in range(64, min(entry, 129)):
            right = min(entry, n + 39)
            if gp[right] == gp[n]:
                continue
            if 3 ** ones_prefix[n] > (1 << (n + 2)):
                continue
            x_n = states[n]
            if x_n in seen_by_n[n]:
                continue
            seen_by_n[n].add(x_n)
            events += 1
            if events > args.event_cap:
                stop_reason = f"event cap at seed {seed}, N={n}"
                break
            seam = v2(x_n + 1)
            genuine[seam][carries[n]] += 1
            shuffled[seam][
                shuffled_carry(words[:n], seed, n, x_n)
            ] += 1
        if stop_reason:
            break
        seeds_completed += 1

    bulk_floor = (events + 99) // 100
    fibre_rows = []
    for seam in sorted(genuine):
        count = sum(genuine[seam].values())
        row_tv = tv(genuine[seam], shuffled[seam])
        fibre_rows.append(
            {
                "seam_v2": seam,
                "events": count,
                "event_fraction": fj(Fraction(count, events)),
                "bulk_at_1_percent": count >= bulk_floor,
                "genuine_carry_occupancy": len(genuine[seam]),
                "shuffled_carry_occupancy": len(shuffled[seam]),
                "TV_genuine_shuffled": fj(row_tv),
                "polylog_169_and_TV_pass": (
                    count >= bulk_floor
                    and len(genuine[seam]) <= 169
                    and row_tv > Fraction(1, 5)
                ),
            }
        )
    bulk_rows = [row for row in fibre_rows if row["bulk_at_1_percent"]]
    rare_small = [
        row
        for row in fibre_rows
        if not row["bulk_at_1_percent"]
        and row["genuine_carry_occupancy"] <= 169
    ]
    survived = any(row["polylog_169_and_TV_pass"] for row in fibre_rows)
    result = {
        "probe": "Q3 S1 per-seam fibre audit",
        "domain": {
            "odd_seed_upper_exclusive": args.seed_limit,
            "N": [64, 128],
            "horizon": 38,
            "W": 2,
            "seeds_completed": seeds_completed,
            "full_scan": stop_reason is None
            and seeds_completed == args.seed_limit // 2,
            "stop_reason": stop_reason,
        },
        "dedup_events": events,
        "bulk_event_floor": bulk_floor,
        "fibres": fibre_rows,
        "bulk_fibre_count": len(bulk_rows),
        "bulk_fibres_passing": sum(
            bool(row["polylog_169_and_TV_pass"]) for row in bulk_rows
        ),
        "rare_small_fibres": rare_small,
        "outcome": (
            "survived-probe" if survived else "falsified-as-probed"
        ),
        "limitation": (
            "A rare seam fibre may have <=169 addresses; without a theorem "
            "forcing cofinal returns into it, this census neither uses nor "
            "rules out that loophole."
        ),
    }
    args.output.write_text(json.dumps(result, indent=2) + "\n")
    print(f"seeds_completed={seeds_completed}")
    print(f"full_scan={result['domain']['full_scan']}")
    print(f"dedup_events={events}")
    print(f"bulk_floor={bulk_floor}")
    for row in bulk_rows:
        print(
            f"bulk seam={row['seam_v2']} events={row['events']} "
            f"occupancy={row['genuine_carry_occupancy']} "
            f"TV={row['TV_genuine_shuffled']['numerator']}/"
            f"{row['TV_genuine_shuffled']['denominator']} "
            f"pass={row['polylog_169_and_TV_pass']}"
        )
    print(f"rare_small_fibres={len(rare_small)}")
    print(f"outcome={result['outcome']}")
    return 0 if survived else 1


if __name__ == "__main__":
    raise SystemExit(main())

