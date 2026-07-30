#!/usr/bin/env python3
"""Null-calibrated audit of the Q3 breadth survivor."""

from __future__ import annotations

import argparse
import json
import random
import time
from collections import Counter
from fractions import Fraction
from pathlib import Path
from typing import Hashable


MODULUS = 7153
SHUFFLE_SEED = 0xD0C5235
REPLICAS = 8


def v2(n: int) -> int:
    if n <= 0:
        raise ValueError(n)
    return (n & -n).bit_length() - 1


def step(x: int) -> int:
    return (3 * x + 1) // 2 if x & 1 else x // 2


def shuffled_carry(
    word: list[int], seed: int, n: int, x_n: int, replica: int
) -> int:
    shuffled = list(word)
    salt = SHUFFLE_SEED ^ (
        replica * 0xD6E8FEB86659FD93
    )
    mix = (
        salt
        ^ (seed * 0x9E3779B185EBCA87)
        ^ (n * 0xC2B2AE3D27D4EB4F)
        ^ (x_n & ((1 << 64) - 1))
    ) & ((1 << 128) - 1)
    random.Random(mix).shuffle(shuffled)
    if sum(shuffled) != sum(word):
        raise AssertionError("shuffle changed O")
    carry = 0
    for j, bit in enumerate(shuffled):
        if bit:
            carry = (
                3 * carry + pow(2, j, MODULUS)
            ) % MODULUS
    return carry


def tv(left: Counter[Hashable], right: Counter[Hashable]) -> Fraction:
    nl = sum(left.values())
    nr = sum(right.values())
    if nl != nr or nl == 0:
        raise AssertionError((nl, nr))
    return Fraction(
        sum(abs(left[k] - right[k]) for k in set(left) | set(right)),
        2 * nl,
    )


def fj(x: Fraction) -> dict[str, int]:
    return {"numerator": x.numerator, "denominator": x.denominator}


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--output", type=Path, required=True)
    ap.add_argument("--seed-limit", type=int, required=True)
    ap.add_argument("--n-min", type=int, default=64)
    ap.add_argument("--n-max", type=int, default=128)
    ap.add_argument("--horizon", type=int, default=38)
    ap.add_argument("--w", type=int, default=2)
    ap.add_argument("--path-cap", type=int, default=10_000)
    ap.add_argument("--event-cap", type=int, default=2_000_000)
    ap.add_argument("--replicas", type=int, default=8)
    ap.add_argument("--deadline-seconds", type=int, default=900)
    args = ap.parse_args()
    if args.seed_limit not in (1 << 16, 1 << 18):
        ap.error("audit domains are exactly 2^16 and 2^18")
    if (
        args.n_min,
        args.n_max,
        args.horizon,
        args.w,
        args.path_cap,
        args.event_cap,
        args.replicas,
    ) != (64, 128, 38, 2, 10_000, 2_000_000, REPLICAS):
        ap.error("registered audit parameter mismatch")
    if not (1 <= args.deadline_seconds <= 900):
        ap.error("deadline must lie in [1,900]")

    deadline = time.monotonic() + args.deadline_seconds
    seen_by_n = {
        n: set() for n in range(args.n_min, args.n_max + 1)
    }
    base_genuine: Counter[Hashable] = Counter()
    s1_genuine: Counter[Hashable] = Counter()
    base_shuffles = [Counter() for _ in range(REPLICAS)]
    s1_shuffles = [Counter() for _ in range(REPLICAS)]
    s1_values = set()
    s2_added_values = set()
    s3_added_values = set()
    raw_events = 0
    dedup_events = 0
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
        carry_mod_prefix = [0]
        for j, bit in enumerate(words):
            ones_prefix.append(ones_prefix[-1] + bit)
            carry_mod_prefix.append(
                (
                    3 * carry_mod_prefix[-1] + pow(2, j, MODULUS)
                    if bit
                    else carry_mod_prefix[-1]
                )
                % MODULUS
            )

        terminal_d3 = 3 if states[-1] == 1 else 1
        d3 = [0] * len(states)
        d3[-1] = terminal_d3
        for j in range(entry - 1, -1, -1):
            d3[j] = max(3 * v2(states[j] + 1), d3[j + 1] - 2)
        good = [
            d3[j] == 3 * v2(states[j] + 1)
            and v2(states[j] + 1) <= 2
            for j in range(entry)
        ]
        good_prefix = [0]
        for flag in good:
            good_prefix.append(good_prefix[-1] + int(flag))

        for n in range(min(entry, args.n_max + 1)):
            if n < args.n_min:
                continue
            right = min(entry, n + args.horizon + 1)
            if good_prefix[right] == good_prefix[n]:
                continue
            ones = ones_prefix[n]
            if 3**ones > (1 << (n + args.w)):
                continue
            raw_events += 1
            x_n = states[n]
            if x_n in seen_by_n[n]:
                continue
            seen_by_n[n].add(x_n)
            dedup_events += 1
            if dedup_events > args.event_cap:
                stop_reason = (
                    f"event cap after seed {seed}, N={n}, "
                    f"dedup={dedup_events}"
                )
                break
            address = carry_mod_prefix[n]
            seam = v2(x_n + 1)
            word = words[:n]
            base_genuine[(address,)] += 1
            s1_genuine[(address, seam)] += 1
            s1_values.add(seam)
            # These are constants on the positive-map census by definition.
            s2_added_values.add((1, -1))
            s3_added_values.add(1)
            for replica in range(REPLICAS):
                shuffled = shuffled_carry(
                    word, seed, n, x_n, replica
                )
                base_shuffles[replica][(shuffled,)] += 1
                s1_shuffles[replica][(shuffled, seam)] += 1
        if stop_reason:
            break
        seeds_completed += 1

    base_observed = tv(base_genuine, base_shuffles[0])
    s1_observed = tv(s1_genuine, s1_shuffles[0])
    observed_increment = s1_observed - base_observed
    null_rows = []
    for replica in range(1, REPLICAS):
        base_null = tv(base_shuffles[0], base_shuffles[replica])
        s1_null = tv(s1_shuffles[0], s1_shuffles[replica])
        null_rows.append(
            {
                "replica": replica,
                "base_TV": fj(base_null),
                "S1_TV": fj(s1_null),
                "S1_increment_over_base": fj(s1_null - base_null),
            }
        )
    max_null_s1 = max(
        Fraction(
            row["S1_TV"]["numerator"], row["S1_TV"]["denominator"]
        )
        for row in null_rows
    )
    max_null_increment = max(
        Fraction(
            row["S1_increment_over_base"]["numerator"],
            row["S1_increment_over_base"]["denominator"],
        )
        for row in null_rows
    )
    full_scan = (
        stop_reason is None and seeds_completed == args.seed_limit // 2
    )
    s1_audit_pass = bool(
        full_scan
        and s1_observed > Fraction(1, 5)
        and s1_observed > max_null_s1
        and observed_increment > max_null_increment
    )
    s2_strict = len(s2_added_values) >= 2
    s3_strict = len(s3_added_values) >= 2
    result = {
        "probe": "Q3 null-calibrated adversarial audit",
        "domain": {
            "odd_seed_upper_exclusive": args.seed_limit,
            "N": [args.n_min, args.n_max],
            "horizon": args.horizon,
            "W": args.w,
            "replicas": REPLICAS,
            "seeds_completed": seeds_completed,
            "full_scan": full_scan,
            "stop_reason": stop_reason,
        },
        "raw_events": raw_events,
        "dedup_events": dedup_events,
        "added_datum_cardinality": {
            "S1": len(s1_values),
            "S2": len(s2_added_values),
            "S3": len(s3_added_values),
        },
        "strictly_stronger_positive_partition": {
            "S1": len(s1_values) >= 2,
            "S2": s2_strict,
            "S3": s3_strict,
        },
        "observed": {
            "base_TV": fj(base_observed),
            "S1_TV": fj(s1_observed),
            "S1_increment_over_base": fj(observed_increment),
        },
        "null_battery": null_rows,
        "max_null_S1_TV": fj(max_null_s1),
        "max_null_S1_increment": fj(max_null_increment),
        "S1_audit_pass": s1_audit_pass,
        "outcome": (
            "survived-probe" if s1_audit_pass else "falsified-as-probed"
        ),
    }
    args.output.write_text(json.dumps(result, indent=2) + "\n")
    print(f"seed_limit={args.seed_limit}")
    print(f"seeds_completed={seeds_completed}")
    print(f"full_scan={full_scan}")
    print(f"dedup_events={dedup_events}")
    print(
        f"base_observed={base_observed.numerator}/"
        f"{base_observed.denominator}"
    )
    print(
        f"S1_observed={s1_observed.numerator}/"
        f"{s1_observed.denominator}"
    )
    print(
        f"observed_increment={observed_increment.numerator}/"
        f"{observed_increment.denominator}"
    )
    print(
        f"max_null_S1={max_null_s1.numerator}/"
        f"{max_null_s1.denominator}"
    )
    print(
        f"max_null_increment={max_null_increment.numerator}/"
        f"{max_null_increment.denominator}"
    )
    print(f"S2_strict={s2_strict}, S3_strict={s3_strict}")
    print(f"S1_audit_pass={s1_audit_pass}")
    print(f"outcome={result['outcome']}")
    return 0 if s1_audit_pass else 1


if __name__ == "__main__":
    raise SystemExit(main())

