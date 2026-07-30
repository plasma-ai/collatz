#!/usr/bin/env python3
"""Finite census for three explicit sign-sensitive dock encodings."""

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
EPRIME = (1 << 11) - 3**7
SHUFFLE_SEED = 0xD0C5235


def v2_positive(n: int) -> int:
    if n <= 0:
        raise ValueError(n)
    return (n & -n).bit_length() - 1


def seam_minus(x: int) -> int | str:
    return "infinity" if x == 1 else v2_positive(x - 1)


def step_plus(x: int) -> int:
    return (3 * x + 1) // 2 if x & 1 else x // 2


def carry_from_word(word: list[int], modulus: int | None = None) -> int:
    carry = 0
    for j, bit in enumerate(word):
        if bit:
            carry = 3 * carry + (1 << j)
            if modulus is not None:
                carry %= modulus
    return carry


def shuffled_carry(
    word: list[int], seed: int, n: int, x_n: int
) -> tuple[int, bool]:
    shuffled = list(word)
    mix = (
        SHUFFLE_SEED
        ^ (seed * 0x9E3779B185EBCA87)
        ^ (n * 0xC2B2AE3D27D4EB4F)
        ^ (x_n & ((1 << 64) - 1))
    ) & ((1 << 128) - 1)
    random.Random(mix).shuffle(shuffled)
    return carry_from_word(shuffled, MODULUS), sum(shuffled) == sum(word)


def twin_end_state(word: list[int], carry: int, ones: int) -> tuple[int, bool]:
    """Canonical least positive T_- realization and its endpoint."""
    n = len(word)
    modulus = 1 << n
    residue = carry * pow(3, -ones, modulus) % modulus
    seed = residue if residue else modulus
    x = seed
    ok = True
    for bit in word:
        ok &= (x & 1) == bit and x > 0
        x = (3 * x - 1) // 2 if x & 1 else x // 2
    affine_ok = (1 << n) * x == 3**ones * seed - carry
    return x, bool(ok and affine_ok and x > 0)


def total_variation(
    left: Counter[Hashable], right: Counter[Hashable]
) -> Fraction:
    total_left = sum(left.values())
    total_right = sum(right.values())
    if total_left != total_right or total_left == 0:
        raise ValueError((total_left, total_right))
    keys = set(left) | set(right)
    return Fraction(
        sum(abs(left[key] - right[key]) for key in keys),
        2 * total_left,
    )


def frac_json(x: Fraction) -> dict[str, int]:
    return {"numerator": x.numerator, "denominator": x.denominator}


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--output", type=Path, required=True)
    ap.add_argument("--seed-limit", type=int, default=1 << 16)
    ap.add_argument("--n-min", type=int, default=64)
    ap.add_argument("--n-max", type=int, default=128)
    ap.add_argument("--horizon", type=int, default=38)
    ap.add_argument("--w", type=int, default=2)
    ap.add_argument("--path-cap", type=int, default=10_000)
    ap.add_argument("--event-cap", type=int, default=2_000_000)
    ap.add_argument("--deadline-seconds", type=int, default=900)
    args = ap.parse_args()
    if (
        args.seed_limit,
        args.n_min,
        args.n_max,
        args.horizon,
        args.w,
        args.path_cap,
        args.event_cap,
    ) != (1 << 16, 64, 128, 38, 2, 10_000, 2_000_000):
        ap.error("registered Q3 finite domain mismatch")
    if not (1 <= args.deadline_seconds <= 900):
        ap.error("deadline must lie in [1,900]")
    if EPRIME != -139:
        raise AssertionError(EPRIME)

    deadline = time.monotonic() + args.deadline_seconds
    seen_by_n = {
        n: set() for n in range(args.n_min, args.n_max + 1)
    }
    hist = {
        name: {
            "genuine": Counter(),
            "shuffled": Counter(),
            "twin": Counter(),
        }
        for name in ("S1", "S2", "S3")
    }
    raw_carry = [0] * MODULUS
    dedup_carry = [0] * MODULUS
    raw_events = 0
    dedup_events = 0
    prefixes_checked = 0
    seeds_completed = 0
    max_preperiod = 0
    pd_failures: list[object] = []
    affine_failures: list[object] = []
    twin_failures: list[object] = []
    shuffle_failures: list[object] = []
    examples: list[dict[str, object]] = []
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
            states.append(step_plus(states[-1]))
        if stop_reason:
            break
        entry = len(states) - 1
        max_preperiod = max(max_preperiod, entry)
        words = [x & 1 for x in states[:-1]]
        ones_prefix = [0]
        carry_full_prefix = [0]
        carry_mod_prefix = [0]
        for j, bit in enumerate(words):
            ones_prefix.append(ones_prefix[-1] + bit)
            if bit:
                carry_full_prefix.append(
                    3 * carry_full_prefix[-1] + (1 << j)
                )
                carry_mod_prefix.append(
                    (3 * carry_mod_prefix[-1] + pow(2, j, MODULUS))
                    % MODULUS
                )
            else:
                carry_full_prefix.append(carry_full_prefix[-1])
                carry_mod_prefix.append(carry_mod_prefix[-1])

        terminal_d3 = 3 if states[-1] == 1 else 1
        d3 = [0] * len(states)
        d3[-1] = terminal_d3
        for j in range(entry - 1, -1, -1):
            d3[j] = max(
                3 * v2_positive(states[j] + 1), d3[j + 1] - 2
            )
        suffix = [0] * len(states)
        suffix[-1] = terminal_d3 - 2 * entry
        for j in range(entry - 1, -1, -1):
            suffix[j] = max(
                3 * v2_positive(states[j] + 1) - 2 * j,
                suffix[j + 1],
            )
        for j in range(entry + 1):
            if d3[j] != suffix[j] + 2 * j:
                if len(pd_failures) < 20:
                    pd_failures.append(
                        [seed, j, d3[j], suffix[j] + 2 * j]
                    )

        good = [
            d3[j] == 3 * v2_positive(states[j] + 1)
            and v2_positive(states[j] + 1) <= 2
            for j in range(entry)
        ]
        good_prefix = [0]
        for flag in good:
            good_prefix.append(good_prefix[-1] + int(flag))

        for n in range(min(entry, args.n_max + 1)):
            prefixes_checked += 1
            if n < args.n_min:
                continue
            right = min(entry, n + args.horizon + 1)
            if good_prefix[right] == good_prefix[n]:
                continue
            ones = ones_prefix[n]
            if 3**ones > (1 << (n + args.w)):
                continue
            raw_events += 1
            carry_mod = carry_mod_prefix[n]
            raw_carry[carry_mod] += 1
            x_n = states[n]
            if x_n in seen_by_n[n]:
                continue
            seen_by_n[n].add(x_n)
            dedup_events += 1
            dedup_carry[carry_mod] += 1
            if dedup_events > args.event_cap:
                stop_reason = (
                    f"event cap after seed {seed}, N={n}, "
                    f"dedup={dedup_events}"
                )
                break

            first_good = next(j for j in range(n, right) if good[j])
            word = words[:n]
            carry_full = carry_full_prefix[n]
            if (1 << n) * x_n != 3**ones * seed + carry_full:
                if len(affine_failures) < 20:
                    affine_failures.append([seed, n, "plus"])
            shuffled_address, shuffle_ok = shuffled_carry(
                word, seed, n, x_n
            )
            if not shuffle_ok and len(shuffle_failures) < 20:
                shuffle_failures.append([seed, n])
            twin_x, twin_ok = twin_end_state(word, carry_full, ones)
            if not twin_ok and len(twin_failures) < 20:
                twin_failures.append([seed, n, twin_x])
            twin_address = (-carry_mod) % MODULUS
            seam_plus = v2_positive(x_n + 1)
            seam_twin = seam_minus(twin_x)

            genuine_keys = {
                "S1": (carry_mod, seam_plus),
                "S2": (carry_mod, 1, -1),
                "S3": (carry_mod, 1),
            }
            shuffled_keys = {
                "S1": (shuffled_address, seam_plus),
                "S2": (shuffled_address, 1, -1),
                "S3": (shuffled_address, 1),
            }
            twin_keys = {
                "S1": (twin_address, seam_twin),
                "S2": (twin_address, -1, -1),
                "S3": (twin_address, -1),
            }
            for name in hist:
                hist[name]["genuine"][genuine_keys[name]] += 1
                hist[name]["shuffled"][shuffled_keys[name]] += 1
                hist[name]["twin"][twin_keys[name]] += 1
            if len(examples) < 20:
                examples.append(
                    {
                        "seed": seed,
                        "N": n,
                        "O": ones,
                        "x_N": x_n,
                        "carry_mod_7153": carry_mod,
                        "first_good_offset": first_good - n,
                        "first_good_depth": v2_positive(
                            states[first_good] + 1
                        ),
                        "seam_plus": seam_plus,
                        "shuffled_address": shuffled_address,
                        "twin_address": twin_address,
                        "twin_x_N": twin_x,
                        "seam_twin": seam_twin,
                    }
                )
        if stop_reason:
            break
        seeds_completed += 1

    candidate_rows = []
    any_survivor = False
    for name in ("S1", "S2", "S3"):
        genuine = hist[name]["genuine"]
        shuffled = hist[name]["shuffled"]
        twin = hist[name]["twin"]
        tv_shuffled = total_variation(genuine, shuffled)
        tv_twin = total_variation(genuine, twin)
        genuine_fill = len(genuine)
        shuffled_fill = len(shuffled)
        twin_fill = len(twin)
        clause_a = tv_shuffled > Fraction(1, 5)
        clause_b = (
            10 * twin_fill < 9 * genuine_fill
            or tv_twin > Fraction(1, 5)
        )
        survived = clause_a and clause_b
        any_survivor |= survived
        candidate_rows.append(
            {
                "candidate": name,
                "sample_size_each": sum(genuine.values()),
                "genuine_occupied_classes": genuine_fill,
                "shuffled_occupied_classes": shuffled_fill,
                "twin_occupied_classes": twin_fill,
                "TV_genuine_shuffled": frac_json(tv_shuffled),
                "TV_genuine_twin": frac_json(tv_twin),
                "clause_a_TV_gt_1_over_5": clause_a,
                "clause_b_twin_priced": clause_b,
                "outcome": (
                    "survived-probe" if survived else "falsified-as-probed"
                ),
                "killing_clause": (
                    None
                    if survived
                    else [
                        clause
                        for clause, passed in (
                            ("a", clause_a),
                            ("b", clause_b),
                        )
                        if not passed
                    ]
                ),
            }
        )

    audit_ok = not (
        pd_failures or affine_failures or twin_failures or shuffle_failures
    )
    if not audit_ok:
        any_survivor = False
    outcome = (
        "survived-probe"
        if any_survivor and audit_ok
        else "falsified-as-probed"
    )
    result = {
        "probe": "Q3 sign-sensitive replacement dock finite census",
        "domain": {
            "odd_seed_upper_exclusive": args.seed_limit,
            "N_min": args.n_min,
            "N_max": args.n_max,
            "horizon": args.horizon,
            "W": args.w,
            "path_cap": args.path_cap,
            "event_cap": args.event_cap,
            "shuffle_seed": hex(SHUFFLE_SEED),
            "seeds_completed": seeds_completed,
            "full_seed_scan": stop_reason is None
            and seeds_completed == args.seed_limit // 2,
            "stop_reason": stop_reason,
        },
        "prefixes_checked": prefixes_checked,
        "max_preperiod": max_preperiod,
        "raw_events": raw_events,
        "dedup_events": dedup_events,
        "raw_carry_occupancy": sum(bool(x) for x in raw_carry),
        "dedup_carry_occupancy": sum(bool(x) for x in dedup_carry),
        "audit": {
            "pd_recurrence_failures": pd_failures,
            "plus_affine_failures": affine_failures,
            "twin_realization_failures": twin_failures,
            "shuffle_preservation_failures": shuffle_failures,
            "ok": audit_ok,
        },
        "candidates": candidate_rows,
        "examples": examples,
        "outcome": outcome,
        "scope_limitation": (
            "This verdict concerns the explicit D=7153 finite encoding and "
            "the canonical finite-word twin control only; it does not decide "
            "all sign-sensitive states or any divergent-germ statement."
        ),
    }
    args.output.write_text(json.dumps(result, indent=2) + "\n")
    print(f"seeds_completed={seeds_completed}")
    print(f"stop_reason={stop_reason}")
    print(f"prefixes_checked={prefixes_checked}")
    print(f"raw_events={raw_events}")
    print(f"dedup_events={dedup_events}")
    print(
        "carry_occupancy="
        f"{result['dedup_carry_occupancy']}/{MODULUS}"
    )
    print(f"audit_ok={audit_ok}")
    for row in candidate_rows:
        print(
            f"{row['candidate']}: "
            f"TV_gs={row['TV_genuine_shuffled']['numerator']}/"
            f"{row['TV_genuine_shuffled']['denominator']} "
            f"TV_gt={row['TV_genuine_twin']['numerator']}/"
            f"{row['TV_genuine_twin']['denominator']} "
            f"fills={row['genuine_occupied_classes']}/"
            f"{row['twin_occupied_classes']} "
            f"outcome={row['outcome']}"
        )
    print(f"outcome={outcome}")
    return 0 if outcome == "survived-probe" else 1


if __name__ == "__main__":
    raise SystemExit(main())

